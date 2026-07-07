import requests

def send_request(url):
    """It send requests messages to the given url."""
    try:
        response = requests.get(url)
    except requests.exceptions.ConnectionError:
        response = None
    return response

def main():
    """It runs and test the function of this module."""

    url = "https://www.youtube.com/"

    response = send_request(url)
    
    if response is None:
        print("Something is wrong")
    else:
        print("It worked")
        
if __name__ == "__main__":
    main()