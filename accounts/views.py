from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from .serializers import RegisterSerializer, LoginSerializer



@api_view(["POST"])
def register_api_view(request):
    data = request.data
    print("before", data)

    username = data.get("username", None)
    password = data.get("password", None)
    confirm_password = data.get("confirm", None)

    data.pop("username", None)
    data.pop("password", None)
    data.pop("confirm", None)

    if not username or not password:
        return Response({"error": "username and password must be set"}, status=status.HTTP_400_BAD_REQUEST)

    if password != confirm_password:
        return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

    print(data.keys())
    for item in data.keys():
        if item not in ("email", "first_name", "last_name"):
            return Response({"error": f"User hasn't {item} field"}, status=status.HTTP_400_BAD_REQUEST)

    print("after", data)
    user = User.objects.create_user(username=username, password=password, **data)
    print(request.data)

    return Response({"message": "User created"}, status=status.HTTP_201_CREATED)


@api_view(["POST"])
def register_user_api_view(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created"}, status=status.HTTP_201_CREATED)
    return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)



@api_view(["POST"])
def login_api_view(request):
    data = request.data
    username = data.get("username", None)
    password = data.get("password", None)

    if not username or not password:
        return Response({"error": "username and password must be set"}, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        serializer = LoginSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response({"error": "Credentials error"}, status=status.HTTP_400_BAD_REQUEST)



@api_view(["GET"])
def logged_out_view(request):
    logout(request)
    return Response({"message": "User logged out!"}, status=status.HTTP_200_OK)

