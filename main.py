from app.agent import create_agent

def main():
    agent = create_agent()
    response = agent.run("Explain temple donation management in simple terms")
    print(response)

if __name__ == "__main__":
    main()
