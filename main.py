from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openrouter import ChatOpenRouter

load_dotenv()


def main():
    information = """...your Elon Musk information..."""

    summary_template = """
    Given the information {information} about a person, create:

    1. A short summary.
    2. Two interesting facts about them.
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOpenRouter(
        model="openai/gpt-6-luna"
    )

    chain = summary_prompt_template | llm

    response = chain.invoke({
        "information": information
    })

    print(response.content)


if __name__ == "__main__":
    main()