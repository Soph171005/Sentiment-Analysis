import tkinter as tk
from textblob import TextBlob

#Function to analyze sentiment
def analyze_sentiment():      
    review = input_text.get("1,0", tk.END).strip()
    if review:
        blob = TextBlob(review)
        polarity = blob.sentiment.polarity

        if polarity > 0.6:
            result = "Positive"
        elif polarity < -0.1:
            result = "Negative"
        else:
            result = "Neutral"

        output_label.config(text=f"Sentiment: {result}", font=("Arial",14,"bold"))
    else:
        output_label.config(text="Please enter a review.", font=("Arial",12))

root = tk.Tk()
root.title("Consumer Sentiment Analyzer")
root.geometry("400x300")
root.configure(bg="#f0f0f0")

title = tk.Label(root, text="Enter Customer Review:", font=("Arial,14"), bg="#f0f0f0")
title.pack(pady=10)

input_text = tk.Text(root, height=5, width=40, font=("Arial,12"))
input_text.pack(pady=5)

analyze_btn = tk.Button(root, text= "Analyze Sentiment", command=analyze_sentiment, bg="#4CAF50", fg="white")
analyze_btn.pack(pady=10)

output_label = tk.Label(root, text="", font= ("Arial",14), bg="black")
output_label.pack(pady=10)

root.mainloop()