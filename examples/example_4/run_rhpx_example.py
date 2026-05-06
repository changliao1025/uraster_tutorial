import os, sys, platform
from pyearth.toolbox.management.raster.resample import resample_raster
from uraster.classes.uraster import uraster
from uraster.utility import create_resource_symlinks

iFlag_debug = 1
if iFlag_debug == 1:
    #use local input data for debugging (assumes you have the example data in the expected directory structure)
    paths = {"input": '/compyfs/liao313/00raw/uraster/uraster_data/example_4/input',
             "output": '/compyfs/liao313/00raw/uraster/uraster_data/example_4/output'}
    #create symbolic links to the input data if they don't exist (for easier access in the code)
    create_resource_symlinks( source_example=3,
                             target_example=4,
            target_dir=paths["input"],
            filenames=None,
            file_patterns=['*.tif', '*.tiff', '*.nc', '*.hdf'],
            resource_type='raster'
    )
else:
    from uraster.utility import get_example_paths
    print("Downloading example 4 input data...")
    paths = get_example_paths(example_number=4, iUse_other_example_raster=3)


sFolder_input = paths["input"]
print(f"Input data cached at: {sFolder_input}")
# Set up output directory relative to current working directory
sFolder_output = paths["output"]
os.makedirs(sFolder_output, exist_ok=True)
print(f"Output directory: {sFolder_output}")


# Convert absolute paths to relative paths
sFilename_source_mesh = os.path.join(
    sFolder_input, "rhealpix_China_res6.geojson"
)  # use the L10-100 test mesh
sFilename_raster = os.path.join(sFolder_input, "China_CH4_emission_2020.tif")

sFilename_target_mesh = os.path.join(sFolder_output, "uraster.geojson")
sFilename_mesh_png = os.path.join(sFolder_output, "mesh.jpg")
sFilename_raster_png = os.path.join(sFolder_output, "raster.png")
sFilename_variable_png = os.path.join(sFolder_output, "uraster.png")
sFilename_variable_animation = os.path.join(sFolder_output, "uraster.mp4")


def main():
    aConfig = dict()
    aConfig["sFilename_source_mesh"] = (
        sFilename_source_mesh  # use the L10-100 test mesh
    )
    aFilename_source_raster = []
    sFilename_source_raster_resample = sFilename_raster.replace(".tif", "_resample.tif")
    # resample_raster(sFilename_raster, sFilename_source_raster_resample, 1.0, 1.0, sResampleAlg='average', dMissing_value_source =0)
    aFilename_source_raster.append(sFilename_raster)  #
    aConfig["aFilename_source_raster"] = aFilename_source_raster
    aConfig["sFilename_target_mesh"] = sFilename_target_mesh

    pRaster = uraster(aConfig)
    pRaster.setup()
    pRaster.report_inputs()
    # visualize source mesh at the Wuhan City area
    dLongitude_focus_in = (pRaster.aExtent_rasters[0] + pRaster.aExtent_rasters[2]) / 2
    dLatitude_focus_in = (pRaster.aExtent_rasters[1] + pRaster.aExtent_rasters[3]) / 2
    pRaster.visualize_source_mesh(
        sFilename_out=sFilename_mesh_png,
        dLongitude_focus_in=dLongitude_focus_in,
        dLatitude_focus_in=dLatitude_focus_in,
    )
    # pRaster.visualize_raster(sFilename_out=sFilename_raster_png)

    pRaster.run_remap(iFlag_weighted_average_in=False)
    pRaster.report_outputs()
    sColormap = "terrain"

    # Optional visualization and animation (disabled by default in this script)
    pRaster.visualize_target_mesh(
        sFilename_out=sFilename_variable_png,
        sColormap=sColormap,
        dLongitude_focus_in=dLongitude_focus_in,
        dLatitude_focus_in=dLatitude_focus_in,
    )


    pRaster.cleanup()

    print("done")


if __name__ == "__main__":
    main()
