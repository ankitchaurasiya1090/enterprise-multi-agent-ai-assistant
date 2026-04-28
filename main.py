from agents.planner_agent import planner_agent

    user_query = input("Enter your enterprise task: ")
    return clean_text(user_query)


def process_workflow(user_query):
    log("Starting AI workflow execution...")

    # Step 1: Planning Agent
    log("Planner Agent is analyzing the request...")
    plan = planner_agent(user_query)
    print(f"
[Planner Agent Output]
{plan}
")

    # Step 2: Retrieval Agent
    log("Retrieval Agent is fetching relevant knowledge...")
    retrieved_data = retrieval_agent(plan)
    print(f"[Retrieval Agent Output]
{retrieved_data}
")

    # Step 3: Knowledge Graph Agent
    log("Graph Agent is querying Neo4j knowledge graph...")
    graph_result = graph_agent(user_query)
    print(f"[Graph Agent Output]
{graph_result}
")

    # Step 4: Executor Agent
    log("Executor Agent is performing workflow actions...")
    execution_result = executor_agent(
        retrieved_data + " | " + graph_result
    )
    print(f"[Executor Agent Output]
{execution_result}
")

    # Step 5: Final Response Agent
    log("Response Agent is generating final optimized response...")
    final_response = response_agent(execution_result)

    return final_response


def main():
    display_banner()

    try:
        user_query = get_user_input()

        if not user_query:
            print("No input provided. Please enter a valid task.")
            return

        final_response = process_workflow(user_query)

        print("=" * 60)
        print("FINAL RESPONSE")
        print("=" * 60)
        print(final_response)
        print("=" * 60)

        log("Workflow completed successfully.")

    except Exception as e:
        log(f"System Error: {str(e)}")
        print("Something went wrong during execution.")


if __name__ == "__main__":
    main()