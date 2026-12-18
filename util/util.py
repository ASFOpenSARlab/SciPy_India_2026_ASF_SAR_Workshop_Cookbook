import contextlib
import os
from pathlib import Path
from typing import Union, Tuple

import dask.array as da
import h5py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.ticker import MaxNLocator

@contextlib.contextmanager
def work_dir(work_pth: Union[Path, str]):
    """
    Temporarily change directories, within the scope of a with statement.
    Useful when invoking scripts that only input files from the current working directory.

    Usage:
    with work_dir(work_pth):
        do_things()
    """
    cwd = Path.cwd()
    os.chdir(work_pth)
    try:
        yield
    finally:
        os.chdir(cwd)

def get_mintpy_vmin_vmax(
    dataset_path: os.PathLike, 
    dataset_name: str, 
    mask_path: os.PathLike=None,
    stack_depth_limit: int=None,
    bottom_percentile: float=0.0) -> Tuple[float, float]:
    """
    Takes: 
    dataset_path: path to a MintPy hdf5 dataset
    dataset_name: name of the dataset to examine in the hdf5
    mask_path: path to a MintPy hdf5 dataset containing a coherence mask (such as 'maskTempCoh.h5')
    stack_depth_limit: Max number of images in stack to examine
    bottom_percentile: lower end of the percentile you would like to use for vmin, vmax
                       The upper end of the percentile will be symetrical with the passed lower end.
                       Passing 0.05 as the bottom_percentile will result in 1.0 - 0.05 = 0.95 being used for the high end

    Returns: vmin, vmax values covering the data (or masked data), centered at zero
    """
    q = [bottom_percentile, (1-bottom_percentile)]

    with h5py.File(dataset_path, 'r') as f:
        ds = f[dataset_name]
        if len(ds.shape) > 2:
            chunks = (1, 2048, 2048)
            axis=(0, 1, 2)
        else:
            chunks = (2048, 2048)
            axis=(0, 1)
        darr = da.from_array(ds, chunks=chunks)

        # Avoids loading large datasets
        # Selects stack_depth_limit evenly spaced time steps
        if len(ds.shape) > 2 and ds.shape[0] >= stack_depth_limit * 2:
            stride = ds.shape[0] // stack_depth_limit
            darr = darr[::stride, :, :]

        if mask_path:
            with h5py.File(mask_path, 'r') as m:
                mask = m["mask"]
                darr *= mask
                min, max = da.nanpercentile(darr, q, axis=axis).compute()
        else:
            min, max = da.nanpercentile(darr, q, axis=axis).compute()

    vmax = np.nanmax([np.abs(min), np.abs(max)])
    return (vmax*-1, vmax)


def plot_reference_point(mintpy_dir):
    mintpy_dir = Path(mintpy_dir)

    with h5py.File(mintpy_dir / 'inputs/ifgramStack.h5') as f:
        ref_y, ref_x = int(f.attrs['REF_Y']), int(f.attrs['REF_X'])
        ref_phase = f['unwrapPhase'][:, ref_y, ref_x]

    with h5py.File(mintpy_dir / 'maskConnComp.h5') as f:
        mask = f['mask'][:]

    with h5py.File(mintpy_dir / 'avgSpatialCoh.h5') as f:
        coh = f['coherence'][:]

    def format_coord(x, y):
        col = int(np.floor(x + 0.5))
        row = int(np.floor(y + 0.5))

        if 0 <= row < coh.shape[0] and 0 <= col < coh.shape[1]:
            return (
                f'x={col}, y={row}, '
                f'coherence={coh[row, col]:.3f}, '
                f'valid={bool(mask[row, col])}'
            )

        return ''

    fig, axs = plt.subplots(
        1, 2,
        figsize=(14, 4.5),
        sharex=True,
        sharey=True,
        layout='constrained'
    )

    kw = dict(origin='upper', interpolation='nearest')

    im0 = axs[0].imshow(
        mask.astype(int),
        cmap=ListedColormap(['0.25', '0.85']),
        vmin=-0.5,
        vmax=1.5,
        **kw
    )

    cbar = fig.colorbar(im0, ax=axs[0], ticks=[0, 1], shrink=0.8)
    cbar.ax.set_yticklabels(['masked', 'valid'])
    axs[0].set_title('Connected component mask')

    im1 = axs[1].imshow(
        coh, cmap='viridis', vmin=0, vmax=1, **kw
    )

    fig.colorbar(
        im1, ax=axs[1], shrink=0.8,
        label='Average spatial coherence'
    )

    axs[1].set_title(
        f'Spatial Coherence (reference pixel = {coh[ref_y, ref_x]:.2f})'
    )

    for ax in axs:
        ax.plot(
            ref_x, ref_y, 'o',
            ms=11, mfc='none', mec='black', mew=0.7,
            label=f'Reference (y={ref_y}, x={ref_x})'
        )

        ax.legend(loc='upper right')
        ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=5))
        ax.yaxis.set_major_locator(MaxNLocator(integer=True, nbins=5))
        ax.format_coord = format_coord
        ax.set_xlabel('X (column)')

    axs[0].set_ylabel('Y (row)')
    plt.show()

    print('Reference point in connected component mask:',
          bool(mask[ref_y, ref_x]))

    print('Reference point valid in every interferogram:',
          bool(np.all(np.isfinite(ref_phase) & (ref_phase != 0))))