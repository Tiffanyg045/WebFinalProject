from django.contrib.messages.api import success
from django.core.files import images
from django.shortcuts import render
from django.shortcuts import redirect
from django.http import JsonResponse #need for AJAX favoriting function
import requests
from datetime import datetime
from .forms import FavoritesForm
from .models import Favorites, Notes


def searchcheck(request):
    keyword = request.GET.get("keyword")
    city = request.GET.get("location")

def notes(request):
    if request.method == "POST":
        eventid = request.POST.get("eventid")
        notetext = request.POST.get("note","")

        Notes.objects.update_or_create(
            eventid=eventid,
            defaults={"notes": notetext}
        )

        return JsonResponse({
            "success": True,
            "message": "Note saved"
        })

    return JsonResponse({"success": False}, status=400)

def delete_favorites(request):

    if request.method == "POST":
        eventid = request.POST.get("eventid")
        favorite = Favorites.objects.filter(eventid=eventid)

        if favorite.exists(): #checking if there and being unchecked
            favorite.delete()
            return JsonResponse(
                {
                    "favorite": False,
                    "message": "Favorites deleted"
                }
            )
        favorite = Favorites.objects.create(eventid=eventid)

        return JsonResponse(
            {
                "favorite": True,
                "message":"Favorites deleted"
            }
        )
    return JsonResponse(
        {
            "success": True,
        }
    )

def index(request):

    events_array = []

    if request.method == "POST":

        #get the user's inputs
        genre = request.POST.get("genre")
        location = request.POST.get("location")

        #check invalid and output
        if genre == "" or location == "":
            return render(request, "index.html", {
                "badoutput": "Please enter a valid genre and location."
            })

        #check valid no values

        response = requests.get(
            "https://app.ticketmaster.com/discovery/v2/events.json",
            params={
                "apikey": "Mwx8MWeGPvGOMa0U1jEEU8uupUTimKqc",
                "classificationName": genre,
                "city": location,
                "sort": "date,asc"
            }
        )

        data = response.json()

        if "_embedded" not in data:
            return render(request, "index.html", {
                "badoutput": "No matching events found."
            })

        else:

            events = data["_embedded"]["events"]

            for event in events:
                name = event["name"]
                images = event.get("images", [])
                imageurl = ""
                if images:
                    currentlargestimage = images[0]
                    for image in images:
                        if (image["height"] * image["width"]) > (currentlargestimage["height"] * currentlargestimage["width"]):
                            currentlargestimage = image
                    imageurl = currentlargestimage["url"]
                date = event["dates"]["start"]["localDate"]
                if date != "TBA":
                    date_object = datetime.strptime(date, "%Y-%m-%d")
                    date = date_object.strftime("%a %b %d %Y")
                time = event["dates"]["start"].get("localTime","TBA")
                if time != "TBA":
                    time_object = datetime.strptime(time, "%H:%M:%S")
                    time = time_object.strftime("%I:%M %p").lstrip("0")
                venues = event.get("_embedded", {}).get("venues", [])
                venue = venues[0] if venues else {}
                city = venue.get("city", {}).get("name", "TBA")
                state = venue.get("state", {}).get("name", "")
                streetaddress = venue.get("address", {}).get("line1", "Address TBA")
                ticketlink = event["url"]
                id = event["id"]
                favorited = Favorites.objects.filter(eventid=id)
                noteVal = Notes.objects.filter(eventid=id).first()

                event_info = {
                    "name": name,
                    "image": imageurl,
                    "date": date,
                    "time": time,
                    "venue": venue,
                    "city": city,
                    "state": state,
                    "streetaddress": streetaddress,
                    "ticketlink": ticketlink,
                    "id": id,
                    "favorite": favorited,
                    "note": noteVal.notes if noteVal else ""
                }
                events_array.append(event_info)

    context = {"events": events_array}

    return render(request,"index.html",context)

def favorites(request):

    if request.method == "POST":
        eventid = request.POST.get("eventid")
        favorited = Favorites.objects.filter(eventid=eventid)

        if favorited.exists():
            favorited.delete()
        else:
            Favorites.objects.create(eventid=eventid)

    return redirect("index")