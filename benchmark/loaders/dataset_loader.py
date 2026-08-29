import csv
import time


class DatasetLoader:

    def __init__(self, adapter):
        self.adapter = adapter


    def load(self, filepath):

        start = time.time()

        nodes = 0
        relationships = 0

        with open(filepath, "r") as file:

            reader = csv.reader(file)

            for row in reader:

                # temporary placeholder
                # convert rows into graph data

                nodes += 1


        end = time.time()

        return {
            "nodes": nodes,
            "relationships": relationships,
            "load_time_seconds": end-start
        }