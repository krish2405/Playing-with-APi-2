from celery_app import Celery

# Setup Celery app with Redis as broker and result backend
app = Celery('mytest', broker='redis://localhost:6379/0', backend='redis://localhost:6379/0')

# Define a test task
@app.task
def add(x, y):
    return x + y

if __name__ == '__main__':
    # Submit task to Redis
    result = add.delay(5, 7)

    print(f"Task submitted. ID: {result.id}")
    print("Waiting for result...")

    # Retrieve result (optional; requires backend configured)
    print("Result:", result.get(timeout=10))
