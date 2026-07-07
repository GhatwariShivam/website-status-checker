# It contains the functions used for displaying the information.

def display_url(response):
    """It display url."""
    print("URL:", response.url)

def display_status_code(response):
    """It display status code."""
    print("Status Code:", response.status_code)
    
def display_elapsed_time(response):
    """It display elapsed time."""
    elapsed_time = response.elapsed
    hours, minutes, seconds = elapsed_time.__str__().split(":")
    print("Time Taken:", seconds, "seconds")
    # print(elapsed_time)
    
def display_headers(response, *headers):
    """It display the given headers."""
    print("Headers:")
    for header in headers:
        print(f"\t{header}: {response.headers[header]}")

def display_information(response):
    """It display the information neatly."""
    print("\nInformation:\n")   
    display_url(response)
    display_status_code(response)
    display_elapsed_time(response)
    display_headers(response, "server", "content-type", "date")