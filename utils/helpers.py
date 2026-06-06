import time

def retry(func, retries=3):

    for i in range(retries):

        try:
            return func()

        except Exception as e:

            if i == retries - 1:
                raise e

            print(f"Retrying... Attempt {i+1}")
            time.sleep(2)