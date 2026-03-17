from show_graph import get_coords_and_create_image
from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
from dal import Dal
from logger import log_event

log_event("info","the swager start..")

dal = Dal()
app = FastAPI(title="analitic_about_data")

@app.get("/target_with_high_priorty")
def all_priorty_1_or_2():
    try:
        result =  dal.get_all_target_with_priorty_1_or_2()
        log_event("info","the endpoint work successfuly")
        return result
    except Exception as e:
        log_event("error","the endpoint not work")
        raise HTTPException(status_code=400,detail=f"the endpoint not work beacose: {e}")


@app.get("/intel_signal_type")
def count_all_signal_by_type():
    try:
        result= dal.get_the_count_of_signal_type()
        log_event("info","the endpoint work successfuly")
        return result
    except Exception as e:
        log_event("error","the endpoint not work")
        raise HTTPException(status_code=400,detail=f"the endpoint not work beacose: {e}")

@app.get("/unknow_target")
def get_top_3_target_that_show():
    try:
        result =  dal.get_the_top_3_unknow_entity_id()
        log_event("info","the endpoint work successfuly")
        return result
    except Exception as e:
        log_event("error","the endpoint not work")
        raise HTTPException(status_code=400,detail=f"the endpoint not work beacose: {e}")

@app.get("/target_that_changed_location")
def all_target_that_movment_in_night():
    try:
        result = dal.get_entities_that_movment_at_night()
        log_event("info","the endpoint work successfuly")
        return result
    except Exception as e:
        log_event("error","the endpoint not work")
        raise HTTPException(status_code=400,detail=f"the endpoint not work beacose: {e}")

@app.get("/vizoalizetion_of_movment_target/{entity_id}")
def doing_vizoalizetion_of_movment_target_by_name(entity_id):
    try:
        coords = dal.targat_movment_by_id(entity_id)
        path = get_coords_and_create_image(coords)
        log_event("info","the endpoint work successfuly")
        return FileResponse(path)
    except Exception as e:
        log_event("error","the endpoint not work")
        raise HTTPException(status_code=400,detail=f"the endpoint not work beacose: {e}")