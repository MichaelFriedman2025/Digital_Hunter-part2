from show_graph import get_coords_and_show_graph
from fastapi import FastAPI
from fastapi.responses import FileResponse
from dal import Dal
import uvicorn

dal = Dal()
app = FastAPI(title="analitic_about_data")


@app.get("/target_with_high_priorty")
def all_priorty_1_or_2():
    return dal.get_all_target_with_priorty_1_or_2()

@app.get("/intel_signal_type")
def count_all_signal_by_type():
    return dal.get_the_count_of_signal_type()

@app.get("/unknow_target")
def get_top_3_target_that_show():
    return dal.get_the_top_3_unknow_entity_id()

@app.get("/target_that_changed_location")
def all_target_that_movment_in_night():
    return dal.get_entities_that_movment_at_night()

@app.get("/vizoalizetion_of_movment_target/{entity_id}")
def doing_vizoalizetion_of_movment_target_by_name(entity_id):
    coords = dal.targat_movment_by_id(entity_id)
    get_coords_and_show_graph(coords)
    return FileResponse("coords.png")

if __name__=="__main__":
    uvicorn.run("main:app")