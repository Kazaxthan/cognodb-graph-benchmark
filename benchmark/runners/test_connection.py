from benchmark.adapters.cognodb import CognoDBAdapter


db = CognoDBAdapter()

try:
    db.connect()

    result = db.run_query(
        """
        RETURN "Connected Successfully" AS status
        """
    )

    print(result)

finally:
    db.close()