from graph import build_graph


def main():
    topic = input("Enter a topic: ")

    graph = build_graph()

    res = graph.invoke({
        "topic": topic
    })

    print(res["final_report"])
    # for event in graph.stream({"topic": topic}):
    #     print(event)

if __name__ == "__main__":
    main()