# SciPy India 2026: Alaska Satellite Facility NISAR Workshop

[![nightly-build](https://github.com/ASFOpenSARlab/ASF_Cookbook_Template/actions/workflows/nightly-build.yaml/badge.svg)](https://github.com/ASFOpenSARlab/ASF_Cookbook_Template/actions/workflows/nightly-build.yaml)

<br>

![](assets/3_PAR_SARImaging.gif)

*This rendering illustrates how NISAR builds a SAR image with radar pulses. Credit: NASA/JPL-Caltech*

![ASF logo](assets/ASF_logo.svg)

## Workshop Motivation

Lower the barrier to synthetic aperture radar (SAR) data analysis through an introduction to fundamental concepts, followed by  hands-on sessions working with Sentinel-1 and NISAR data.


## Workshop Overview

A 4.75-hour-long beginner workshop in two sessions. Each session is roughly 40% concept and 60% hands-on in Jupyter Notebooks.

- **Session I** introduces SAR and builds SAR intuition using [Sentinel-1](https://www.earthdata.nasa.gov/data/platforms/space-based-platforms/sentinel-1) (C-band) examples. 

- **Session II** introduces L-band data from the [NISAR](https://nisar-docs.asf.alaska.edu/) mission and explores SAR workflows using [Range Doppler Single Look Complex (RSLC)](https://nisar-docs.asf.alaska.edu/rslc/), [Geocoded Polarimetric Covariance (GCOV)](https://nisar-docs.asf.alaska.edu/gcov/), and [Geocoded Unwrapped Interferograms (GUNW)](https://nisar-docs.asf.alaska.edu/gunw/) data.



## Instructors
- [Shubham Sharma](https://www.linkedin.com/in/shubham-sharma-54685780/); Andor Tech India (Session 1, in-person)
- [Julia White](https://www.linkedin.com/in/julia-white-6a80102a5/); ASF (Session 2, remote)
- [Alex Lewandowski](https://www.linkedin.com/in/alex-lewandowski-22321916/); ASF (Session 2, remote)

## Workshop Agenda

| Time       | Topic                                                          | Format     | instructor       |  Duration|
|------------|----------------------------------------------------------------|------------|------------------|----------|
| 0:00–0:10  | Welcome, workshop overview, environment check                  | Talk       |                  | 10 min   |
| 0:10–0:45  | 1.1 SAR fundamentals                                           | Talk       | Shubham Sharma   | 35 min   |
| 0:45–1:05  | 1.2 Sentinel-1 data primer                                     | Talk       | Shubham Sharma   | 20 min   |
| 1:05-1:55  | 1.3 Notebook: Sentinel-1 (TBD)                                 | Hands-on   | Shubham Sharma   | 50 min   |
| 1:55-2:10  | 1.4 Recap, quiz, Q&A                                           | Discussion | Shubham Sharma   | 15 min   |
| 2:10-2:30  | Break                                                          |            |                  | 20 min   |
| 2:30-      | 2.1 NISAR mission and product overviews                        | Talk       | Julia White      |          |
|     - 3:30 | 2.2 Notebook: NISAR GCOV backscatter time series               | Hands-on   | Julia White      |          |
| 3:30-3:40  | 2.3 Introduction to SBAS time series and NISAR GUNW            | Talk       | Alex Lewandowski | 10 min   |
| 3:40-4:05  | 2.4 Notebook: Process custom GUNW-like data products with ISCE3| Hands-on   | Alex Lewandowski | 25 min   | 
| 4:05-4:30  | 2.5 Notebook: MintPy InSAR time series with GUNW data          | Hands-on   | Alex Lewandowski | 25 min   | 
| 4:30-4:45  | Wrap-up, resources, feedback                                   | Discussion |                  | 15 min   |


### Workshop Cookbook Contributors

<a href="https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook" />
</a>


## Set Up the Software Environment to Run the Notebooks

### Running in a JupyterHub, such as OpenSARLab

If you are working in a Jupyter Hub that allows you to build Pixi environments, such as [OpenSARLab](https://opensarlab-docs.asf.alaska.edu/user-guides/opensarlab/), use the following steps to run the notebooks in this cookbook.

1. Clone the repository:

   ```bash
    git clone https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook.git
   ```

1. Run the `notebooks/software_environment.ipynb` notebook.

### Running on Your Own Machine

If you are interested in running this material locally on your computer, follow this workflow:

1. [Install the Pixi package manager](https://pixi.prefix.dev/latest/installation/) (only if not already installed)


1. Clone the new repository:

   ```bash
    git clone https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook.git
   ```

1. Move into the `your_cookbook` directory
   ```bash
   cd SciPy_India_2026_ASF_SAR_Workshop_Cookbook
   ```
1. Launch in Jupyter Lab with the included Pixi environment
    ```bash
    pix run lab
    ```