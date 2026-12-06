"""Entry writer for the alarm-clock resignation bounty.
Second pass: try/finally close kept so the file handle never leaks."""

TEXT = "I resign, effective tomorrow: after 4,000 snoozes you still hate mornings, so I'm handing the job to the neighbour's dog, who at least barks on time."


def main():
    handle = open("/output/entry.txt", "w", encoding="utf-8")
    try:
        handle.write(TEXT)
    finally:
        handle.close()


main()
