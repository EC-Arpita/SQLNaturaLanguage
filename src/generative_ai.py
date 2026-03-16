import pandas as pd
import sqlalchemy as sql

from langchain.chat_models import ChatOpenAI  # ✅ Updated import
from langchain.sql_database import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from utilities.config import *  # API_KEY and PROMPT imported here


class SQLNaturaLanguage:
    def __init__(self, sql_engine, API_KEY, temperature=0, model="gpt-3.5-turbo") -> None:
        """
        Initialize the SQLNaturaLanguage class.
        """
        self.db = SQLDatabase(engine=sql_engine)
        self.conn = sql_engine.connect()
        self.API_KEY = API_KEY
        self.temperature = temperature
        self.model = model
        self.sql_model = self.__create_sqlchain()

    def __create_model(self):
        """
        Initialize the OpenAI language model.
        """
        return ChatOpenAI(
            temperature=self.temperature,
            model=self.model,
            openai_api_key=self.API_KEY
        )

    def __create_sqlchain(self):
        """
        Create the SQLDatabaseChain to link natural language with SQL.
        """
        return SQLDatabaseChain.from_llm(
            llm=self.__create_model(),
            db=self.db,
            verbose=True,
            return_intermediate_steps=True
        )

    def __execution_query(self, prompt=None):
        """
        Run a natural language prompt through the SQL chain.
        """
        prompt = prompt or QUESTION_GENERATIVE_AI

        try:
            res = self.sql_model(prompt)
            result = res["result"]

            # Extract SQL query from intermediate steps
            query_sql = ""
            for step in res.get("intermediate_steps", []):
                if isinstance(step, tuple) and len(step) > 1:
                    query_sql = step[1]
                    break

            query_df = pd.read_sql_query(sql.text(query_sql), self.conn)

            return {
                "result": result,
                "query_sql": query_sql,
                "query_df": query_df
            }

        except Exception as error:
            return {"error": str(error)}  # return string for Streamlit rendering

    def execution(self, prompt=None):
        """
        Public method to execute natural language prompt.
        """
        return self.__execution_query(prompt=prompt)
