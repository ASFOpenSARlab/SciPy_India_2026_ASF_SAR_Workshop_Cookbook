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

| Time        | Topic                                                          | Format     | instructor       |  Duration|
|-------------|----------------------------------------------------------------|------------|------------------|----------|
| 9:30–9:40   | Welcome, workshop overview, environment check                  | Talk       |                  | 10 min   |
| 9:40–10:15  | 1.1 SAR fundamentals                                           | Talk       | Shubham Sharma   | 35 min   |
| 10:15–10:35 | 1.2 Sentinel-1 data primer                                     | Talk       | Shubham Sharma   | 20 min   |
| 10:35-11:25 | 1.3 Notebook: Sentinel-1 (TBD)                                 | Hands-on   | Shubham Sharma   | 50 min   |
| 11:25-11:40 | 1.4 Recap, quiz, Q&A                                           | Discussion | Shubham Sharma   | 15 min   |
| 11:40-12:00 | Break                                                          |            |                  | 20 min   |
| 12:00-12:30 | 2.1 NISAR mission and product overviews                        | Talk       | Julia White      | 30 min   |
| 12:00-13:00 | 2.2 Notebook: NISAR GCOV backscatter time series               | Hands-on   | Julia White      | 30 min   |
| 13:00-13:10 | 2.3 Introduction to SBAS time series and NISAR GUNW            | Talk       | Alex Lewandowski | 10 min   |
| 13:10-13:35 | 2.4 Notebook: Process custom GUNW-like data products with ISCE3| Hands-on   | Alex Lewandowski | 25 min   | 
| 13:35-13:55 | 2.5 Notebook: MintPy InSAR time series with GUNW data          | Hands-on   | Alex Lewandowski | 25 min   | 
| 13:55-14:10 | Wrap-up, resources, feedback                                   | Discussion |                  | 15 min   |

<hr>

## Pre-Workshop Setup

**Please complete the following tasks prior to the workshop.**

## Step 1. Prepare to Work with ASF-distributed Data in OpenSARLab 

We will run the workshop notebooks in OpenSARLab, ASF's cloud-platform for running SAR Jupyter Notebook workflows. The notebooks access data from ASF, which requires an Earthdata Login account on which you have accepted ASF's data end-user-license-agreement (EULA).

> [!IMPORTANT]
> **Please follow the instructions in [these slides](https://docs.google.com/presentation/d/1ofwLbIwLfpytbON18XB9LScr1rj57moOesO4GcDFhDs/edit?usp=sharing) to:**
> - Apply for OpenSARLab access
> - Create an Earthdata Login account and accept the ASF data access EULA

## Step 2. Prepare to Run the Workshop Notebooks in OpenSARLab

### Step 2a. Start an OpenSARLab server and open a terminal

1. After completing Step 1 and gaining access to OpenSARLab, log in and start a server.
1. Click the terminal button in a Launcher tab

![](assets/OSL_terminal.png)



### Step 2b. Clone this cookbook repository

1. Run the following command in the terminal:

   ```bash
    git clone https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook.git
   ```

### Step 2c. Build the required software environment


Set Up the Software Environment to Run the Notebooks


1. Run the `SciPy_India_2026_ASF_SAR_Workshop_Cookbook/notebooks/software_environment.ipynb` notebook.

<hr>

### Step 3. Download the pre-staged datasets for Session 1

Open a terminal in OpenSARLab and run the following command:

```
gdown https://drive.google.com/drive/folders/18I5p4Mp4yt7UOtgQ9w7Jh9a9nW8swHR5?usp=sharing
```


## Running on Your Own Machine

If you are interested in running this material locally on your computer, complete the following steps:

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

<hr> 

### How to Use this Cookbook

#### Option 1: View the [website](https://asfopensarlab.github.io/SciPy_India_2026_ASF_SAR_Workshop_Cookbook/)

Explore the notebooks as a non-executable resource, useful for copying and pasting code snippets into your own notebooks and scripts. 

#### Option 2: Clone the cookbook repo and run the notebooks in Jupyter Lab

The steps for cloning the cookbook and setting up the software environment are described above, in previous sections.

**In JupyterLab, it is easiest to navigate the cookbook with its table of contents**

The cookbook's software environment includes [jb-toc](https://pypi.org/project/jb-toc/), an extension that displays a Jupyter Book table of contents in JupyterLab.

![](assets/jb_toc.png)

*Open the `SciPy_India_2026_ASF_SAR_Workshop_Cookbook` directory and then click the JB tab on the left sidebar to navigate the cookbook with its table of contents*

#### Run the notebooks

>[!TIP]
> There are executed copies of each notebook stored in the `executed_notebook_copies` directory. During the workshop, it may be helpful to refer back to a copy of a notebook in its original state.



### Workshop Cookbook Contributors

<a href="https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook" />
</a>