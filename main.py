
def convert_markdown_to_html(markdown_text):

    
    if markdown_text.startswith("# "):
        return "<h1>" + markdown_text[2:] + "</h1>"

    elif markdown_text.startswith("## "):
        return "<h2>" + markdown_text[3:] + "</h2>"

    elif markdown_text.startswith("### "):
        return "<h3>" + markdown_text[4:] + "</h3>"

    elif "**" in markdown_text:
        text = markdown_text.replace("**", "")
        return "<b>" + text + "</b>"

    elif "*" in markdown_text:
        text = markdown_text.replace("*", "")
        return "<i>" + text + "</i>"

    else:
        return "<p>" + markdown_text + "</p>"


print("===== Markdown to HTML Converter =====")

markdown_input = input("Enter Markdown Text: ")

html_output = convert_markdown_to_html(markdown_input)

print("\nConverted HTML:")
print(html_output)