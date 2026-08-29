import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()


class CognoDBAdapter:

    def __init__(self):

        self.uri = os.getenv("COGNODB_URI")
        self.username = os.getenv("COGNODB_USER")
        self.password = os.getenv("COGNODB_PASSWORD")

        self.driver = None


    def connect(self):

        print("Connecting to CognoDB...")

        self.driver = GraphDatabase.driver(
            self.uri,
            auth=(
                self.username,
                self.password
            )
        )

        print("Connected to CognoDB")


    def run_query(self, query):

        with self.driver.session() as session:

            result = session.run(query)

            return result.data()


    def close(self):

        if self.driver:
            self.driver.close()