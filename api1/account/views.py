from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import get_user_model,authenticate
from  rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView,TokenVerifyView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer,TokenRefreshSerializer
from .serializers import SingUpSerializer,LoginSerializer,UserAdminSerializer
from .token import get_tokens_for_user
from rest_framework.permissions import IsAdminUser
from rest_framework.permissions import AllowAny

User=get_user_model()


class CustomTokenObtainPairView(TokenObtainPairView):
    pass 

class CustomTokenRefreshView(TokenRefreshView):
    pass 

class SingUpView(generics.GenericAPIView):
    queryset=User.objects.all()
    serializer_class=SingUpSerializer

    def post(self,request,*args,**kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=User=serializer.save()

        tokens=get_tokens_for_user(User)

        self.response={
                "message":"kullanıcı başarıyla oluştuldu.",
                "token":tokens,
                "user":{
                    "id":user.id,
                    "email":user.email,
                    "first_name":user.first_name,
                    "last_name":user.last_name,
                    "phone":user.phone,
                    "role":"admin" if user.is_seperuser else "user"
                }
        }
        return Response(data=self.response,status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):

    serializer_class = LoginSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get("email")
        password = serializer.validated_data.get("password")

        user = authenticate(
            request,
            email=email,
            password=password
        )

        if user is not None:

            tokens = get_tokens_for_user(user)

            response = {
                "message": "Giriş başarılı",
                "token": tokens,
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "phone": user.phone,
                    "role": "admin" if user.is_superuser else "user"
                }
            }

            return Response(
                data=response,
                status=status.HTTP_200_OK
            )

        return Response(
            data={"message": "Email veya şifre yanlış!"},
            status=status.HTTP_401_UNAUTHORIZED
        )

class AdminUserListView(generics.ListAPIView):
    queryset=User.objects.all().order_by("-id")
    serializer_class=UserAdminSerializer
    permission_classes=[IsAdminUser]


class AdminUserDetailView(generics.RetrieveAPIView):
    queryset=User.objects.all()
    serializer_class=UserAdminSerializer
    permission_classes=[IsAdminUser]