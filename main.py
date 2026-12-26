from checks import check_health, check_database, check_metrics


def main():
    print("Automated System Testing Framework")
    print("----------------------------------")

    check_health()
    check_database()
    check_metrics()

    print("----------------------------------")
    print("Testing complete")


if __name__ == "__main__":
    main()