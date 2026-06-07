from prospeo import test_prospeo

def main():
    print("Starting Outreach Pipeline...")
    
    # Step 1 - Get LinkedIn profiles
    test_prospeo()

    # Step 2 - Get emails (next)
    # Step 3 - Send emails (next)

if __name__ == "__main__":
    main()