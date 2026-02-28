import time
from locust import HttpUser, task, between

class IotUser(HttpUser):
    wait_time = between(1, 5)
    @task
    def access_dashboard(self):
        self.client.get("/")

    @task
    def listen_to_sse(self):
        with self.client.get("/chart-stream", stream=True, name="SSE Stream") as response:
            if response.status_code == 200:
                count = 0
                for line in response.iter_lines():
                    if line:
                        count += 1
                    if count >= 10:
                        break
            else:
                response.failure("SSE Connection failed")