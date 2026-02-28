import asyncio
import random
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sse_starlette.sse import EventSourceResponse
import json
app = FastAPI()
templates = Jinja2Templates(directory="templates")

# @app.get("/", response_class=HTMLResponse)
# async def index(request: Request):
#     return templates.TemplateResponse("index.html", {"request": request})

# @app.get("/sensor-stream")
# async def sensor_stream(request: Request):
#     async def event_generator():
#         while True:
#             if await request.is_disconnected():
#                 break
#             sensors = [
#                 {"id": i, "name": f"Machine {i+1}", "val": random.randint(20, 90)}
#                 for i in range(50)
#             ]
#             html_content = ""
#             for s in sensors:
#                 color_class = "text-red-500" if s['val'] > 75 else "text-emerald-400"
#                 bg_bar = "bg-red-500" if s['val'] > 75 else "bg-blue-500"
#                 html_content += f"""
#                 <div class="bg-slate-800 border border-slate-700 p-4 rounded-xl shadow-lg transition-all">
#                     <div class="flex justify-between items-center mb-2">
#                         <span class="text-slate-400 text-xs font-bold uppercase tracking-wider">{s['name']}</span>
#                         <div class="h-2 w-2 rounded-full {bg_bar} animate-pulse"></div>
#                     </div>
#                     <div class="flex items-baseline gap-1">
#                         <span class="text-3xl font-black {color_class}">{s['val']}</span>
#                         <span class="text-slate-500 text-sm font-bold">°C</span>
#                     </div>
#                     <div class="mt-3 h-1 w-full bg-slate-700 rounded-full overflow-hidden">
#                         <div class="h-full {bg_bar} transition-all duration-500" style="width: {s['val']}%"></div>
#                     </div>
#                 </div>
#                 """
#             yield {
#                 "event": "sensor-update",
#                 "data": html_content
#             }
#             await asyncio.sleep(0.5)

#     return EventSourceResponse(event_generator())

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    # ต้องมี "range": range(20) ส่งไปด้วยเสมอ
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "range": range(20)
    })

@app.get("/chart-stream")
async def chart_stream():
    async def event_generator():
        while True:
            data = [random.randint(10, 100) for _ in range(20)]
            yield {
                "event": "new-data",
                "data": json.dumps(data)
            }
            await asyncio.sleep(1)
    return EventSourceResponse(event_generator())