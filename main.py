import other_tools
import request_tools
import display_tools

def main():
    """It starts the program, takes the url, sends the request and prints the response."""
    
    other_tools.clear_screen()
    
    while True:

        print("\n=====Website Status Checker=====")
        
        print("\nEnter 'q' to exit.")
        url = input("Enter URL: ").strip()
        
        if url.lower() == "q":
            break
        
        response = request_tools.send_request(url)
        
        if response is None:
            print("\nSomething went wrong")
            continue
            

        display_tools.display_information(response)
        
        # input("\nPress <enter> to end...")

if __name__ == "__main__":
    main()