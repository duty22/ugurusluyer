return templates.TemplateResponse(
    request=request,
    name="messages.html",
    context={
        "request": request,
        "messages": messages,
        "title": "Tek Gelen Kutusu"
    }
)