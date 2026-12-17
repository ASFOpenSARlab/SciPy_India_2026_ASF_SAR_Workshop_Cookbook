import contextlib
import os
from pathlib import Path
from typing import Union, Tuple

import dask.array as da
import h5py
import numpy as np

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

