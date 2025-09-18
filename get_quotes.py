import requests
import json

# Get the litclock_annotated.csv file from the GitHub repository
url = "https://raw.githubusercontent.com/JohannesNE/literature-clock/refs/heads/master/litclock_annotated.csv"

try:
    response = requests.get(url)
    response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
    raw_text = response.text
except requests.exceptions.RequestException as e:
    print(f"Error fetching the URL: {e}")

# Add some additional lines to the file, for missing times
lines = raw_text.split("\n")
lines = lines + [
    "06:07|6:07 a.m.|Schedule deviation: departed at 6:07 a.m. instead of 6:00 a.m. due to unscheduled decontamination procedure.|The Rosie Project|Graeme Simsion",
    "06:18|6:18 a.m.|My alarm went off at 6:18 a.m., the extra three minutes a small, pathetic rebellion against the day.|Me Before You|Jojo Moyes",
    "08:21|8:21|The train stops at the signal as usual. I can see the clock on the church tower: 8:21.|The Girl on the Train|Paula Hawkins",
    "10:28|10:28|My watch read 10:28. I'd been gone almost an hour.|Gone Girl|Gillian Flynn",
    "11:46|eleven forty-six|The clock on the wall says eleven forty-six. It’s an old-fashioned thing with a scarred wooden case, a school clock.|The Gone-Away World|Nick Harkaway",
    "12:31|12:31 PM|The digital clock on the dash of his cruiser read 12:31 PM.|Under the Dome|Stephen King",
    "13:36|one thirty-six|The call had come at one thirty-six in the afternoon, and he had been there forty minutes later.|A Scanner Darkly|Philip K. Dick",
    "18:44|18:44|The digital display on the dashboard read 18:44. They had been driving for almost an hour.|The Da Vinci Code|Dan Brown",
]

# Parse the lines into a dictionary of quotes
all_quotes = {}
for line in lines:
    if not line:  # Skip empty lines
        continue
    try:
        data = line.split("|")
        # Check if the line has at least 5 parts before unpacking
        if len(data) >= 5:
            time, time_text, quote, book, author = data[:5]
            if time not in all_quotes:
                all_quotes[time] = []
            all_quotes[time].append({
                "time_text": time_text,
                "quote": quote,
                "book": book,
                "author": author
            })
        else:
            print(f"Skipping malformed line (not enough fields): {line}")
    except Exception as e:
        print(f"Error processing line: {line}. Error: {e}")

# Verify that all times are present
times = []
for hour in range(24):
    for minute in range(60):
        # Format hour and minute with leading zeros
        time_str = f"{hour:02d}:{minute:02d}"
        times.append(time_str)

assert len(times) == 1440, f"Expected 1440 times, got {len(times)}"
assert len(all_quotes) == 1440, f"Expected 1440 quotes, got {len(all_quotes)}"
times_without_quotes = [time for time in times if time not in all_quotes]
assert len(times_without_quotes) == 0, f"Expected 0 times without quotes, got {len(times_without_quotes)}"


# Verify that the time is actually mentioned in the quote
for time, quotes in all_quotes.items():
    for qdata in quotes:
        quote = qdata["quote"]
        time_text = qdata["time_text"]
        if time_text.lower() not in quote.lower():
            print(f"Time text '{time_text}' not found in quote: {quote}")

# Compute the html for the quotes
for time, quotes in all_quotes.items():
    for qdata in quotes:
        html = "<div>\n"
        quote = qdata["quote"]
        time_text = qdata["time_text"]
        book = qdata["book"]
        author = qdata["author"]

        index = quote.lower().find(time_text.lower())
        tlen = len(time_text)
        html += "<p class='quote'>"
        html += quote[:index]
        html += "<span class='time-text'>" + quote[index:index+tlen] + "</span>"
        html += quote[index + tlen:]
        html += "</p>\n"
        
        html += "<p><span class='book'>-- " + book + "</span><span class='author'>, by " + author + "</span></p>\n"

        html += "</div>\n"
        qdata["html"] = html


# Save the quotes to a json file
with open("quotes.json", "w") as f:
    json.dump(all_quotes, f, indent=4)
