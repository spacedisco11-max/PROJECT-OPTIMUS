# import webbrowser

# elif c.lower().startswith("play "):  # require a space after 'play'
#     # get everything after the first whitespace, preserve multi-word titles
#     parts = c.strip().split(maxsplit=1)
#     if len(parts) < 2:
#         print("Please specify a song name, e.g., 'play shape of you'.")
#     else:
#         song = parts[1].strip().lower()
#         link = getattr(musicLibrary, "music", {}).get(song)
#         if not link:
#             print(f"Sorry, I don't know the song '{song}'.")
#         else:
#             webbrowser.open(link)
