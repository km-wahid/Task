from rest_framework.response import Response
class CustomMiddleware():
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        print("bf")
        response = self.get_response(request)
        print("af")
        
        return Response