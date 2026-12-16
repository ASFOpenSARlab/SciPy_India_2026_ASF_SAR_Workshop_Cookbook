
import html

import ipywidgets as widgets
import shapely
from shapely.geometry import shape, mapping
from ipyleaflet import (
    Map,
    DrawControl,
    basemaps,
    WidgetControl,
    basemap_to_tiles,
    TileLayer,
    GeoJSON,
)


def _bounds_to_wkt(west, south, east, north):
    """Build a rectangular WKT polygon (lon lat order)."""
    return (
        "POLYGON(("
        f"{west} {south}, "
        f"{east} {south}, "
        f"{east} {north}, "
        f"{west} {north}, "
        f"{west} {south}"
        "))"
    )


def bbox_to_wkt(bounds):
    """Convert ipyleaflet bounds to WKT (lon lat order)."""
    (south, west), (north, east) = bounds
    return _bounds_to_wkt(west, south, east, north)


def rectangular_aoi_select(aoi=None):
    """
    Generate a map for selecting a rectangular AOI.

    - Draw a rectangle to generate WKT.
    - Paste WKT and click "Show on map" to display it.
    - Copy WKT using Cmd+A/Cmd+C or Ctrl+A/Ctrl+C.
    - Optionally provide an initial AOI.

    Returns a dictionary with the map and WKT textarea.
    """

    m = Map(
        center=(20, 0),
        zoom=2,
        basemap={},
        scroll_wheel_zoom=True,
        layout=widgets.Layout(
            width="800px",
            height="800px",
        ),
    )

    m.add(basemap_to_tiles(basemaps.Esri.WorldImagery))

    labels = TileLayer(
        url=(
            "https://services.arcgisonline.com/ArcGIS/rest/services/"
            "Reference/World_Boundaries_and_Places/MapServer/"
            "tile/{z}/{y}/{x}"
        ),
        attribution="Esri",
        name="Esri Boundaries and Places",
    )
    m.add(labels)

    # WKT input
    wkt_box = widgets.Textarea(
        value="",
        placeholder="Draw a rectangle on the map, or paste WKT here...",
        description="WKT:",
        continuous_update=False,
        layout=widgets.Layout(
            width="500px",
            height="90px",
        ),
    )

    show_button = widgets.Button(
        description="Show on map",
        icon="map",
        tooltip="Draw the WKT in the text box on the map",
        layout=widgets.Layout(
            width="150px",
            height="32px",
        ),
    )

    status = widgets.HTML(
        value="",
        layout=widgets.Layout(
            width="220px",
            height="32px",
        ),
    )

    # Persistent selected AOI layer
    selected_rectangle = GeoJSON(
        data={
            "type": "FeatureCollection",
            "features": [],
        },
        style={
            "color": "#ff0000",
            "weight": 3,
            "fillOpacity": 0.15,
        },
        name="Selected AOI",
    )
    m.add(selected_rectangle)

    state = {"updating": False}

    def set_wkt(value):
        state["updating"] = True
        try:
            wkt_box.value = value
        finally:
            state["updating"] = False

    def show_wkt(wkt, fit=True):
        wkt = (wkt or "").strip()

        if not wkt:
            selected_rectangle.data = {
                "type": "FeatureCollection",
                "features": [],
            }
            status.value = ""
            return

        try:
            geom = shapely.from_wkt(wkt)
        except Exception as e:
            status.value = (
                "<span style='color:#c00'>Invalid WKT: "
                f"{html.escape(str(e))}</span>"
            )
            return

        if geom.is_empty:
            status.value = (
                "<span style='color:#c00'>"
                "WKT geometry is empty</span>"
            )
            return

        selected_rectangle.data = {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "properties": {},
                    "geometry": mapping(geom),
                }
            ],
        }

        if fit:
            west, south, east, north = geom.bounds
            m.fit_bounds([
                [south, west],
                [north, east],
            ])

        status.value = (
            "<span style='color:#080'>"
            "&#10003; Shown on map</span>"
        )

    def on_wkt_change(change):
        if not state["updating"]:
            show_wkt(change["new"])

    wkt_box.observe(on_wkt_change, names="value")

    show_button.on_click(
        lambda _: show_wkt(wkt_box.value)
    )

    # Optional initial AOI
    if aoi is not None:
        if isinstance(aoi, str):
            geom = shapely.from_wkt(aoi)
        elif hasattr(aoi, "__geo_interface__"):
            geom = shape(aoi.__geo_interface__)
        else:
            geom = shape(aoi)

        west, south, east, north = geom.bounds
        bbox = shapely.box(west, south, east, north)

        m.add(
            GeoJSON(
                data={
                    "type": "Feature",
                    "properties": {},
                    "geometry": mapping(bbox),
                },
                style={
                    "color": "#00ffff",
                    "weight": 2,
                    "dashArray": "6 4",
                    "fillOpacity": 0.05,
                },
                name="Input AOI bounding box",
            )
        )

        m.fit_bounds([
            [south, west],
            [north, east],
        ])

        set_wkt(
            _bounds_to_wkt(west, south, east, north)
        )

    # Drawing control
    draw_control = DrawControl(
        rectangle={
            "shapeOptions": {
                "color": "#ff0000",
                "weight": 3,
                "fillOpacity": 0.15,
            }
        },
        polygon={},
        circlemarker={},
        polyline={},
        marker={},
        circle={},
        edit=False,
        remove=False,
    )

    def handle_draw(target, action, geo_json):
        if action != "created":
            return

        selected_rectangle.data = {
            "type": "FeatureCollection",
            "features": [geo_json],
        }

        draw_control.clear()

        coords = geo_json["geometry"]["coordinates"][0]
        lons = [pt[0] for pt in coords]
        lats = [pt[1] for pt in coords]

        set_wkt(
            _bounds_to_wkt(
                min(lons),
                min(lats),
                max(lons),
                max(lats),
            )
        )

        status.value = ""

    draw_control.on_draw(handle_draw)

    button_row = widgets.HBox(
        [show_button, status],
        layout=widgets.Layout(
            width="500px",
            height="38px",
            align_items="center",
            flex_flow="row",
        ),
    )

    controls = widgets.VBox(
        [wkt_box, button_row],
        layout=widgets.Layout(
            width="520px",
            height="145px",
            min_height="145px",
            overflow="visible",
            justify_content="flex-start",
            align_items="flex-start",
            padding="4px",
        ),
    )

    m.add_control(draw_control)

    m.add_control(
        WidgetControl(
            widget=controls,
            position="bottomleft",
        )
    )

    return {
        "map": m,
        "wkt_box": wkt_box,
    }


def rectangular_wkt_bounds(wkt: str) -> dict[str, float]:
    """Return west/south/east/north bounds of a WKT geometry."""
    west, south, east, north = shapely.from_wkt(wkt).bounds

    return {
        "west": west,
        "south": south,
        "east": east,
        "north": north,
    }
