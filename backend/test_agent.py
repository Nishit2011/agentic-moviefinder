from agent import query_movie

# Test with a real movie
print("Testing with 'Inception':")
print(query_movie("Tell me about the movie Inception"))
print("\n" + "="*50 + "\n")

# Test with something that's not a movie
print("Testing with gibberish:")
print(query_movie("Tell me about the movie asdfghjkl123"))