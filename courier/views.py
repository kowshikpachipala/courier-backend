from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from .models import Courier
from .serializers import CourierSerializer


class CourierViewSet(viewsets.ModelViewSet):
    queryset = Courier.objects.all()   # 👈 IMPORTANT LINE
    serializer_class = CourierSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        tracking_id = self.request.query_params.get('tracking_id')

        if tracking_id:
            queryset = queryset.filter(tracking_id=tracking_id)

        return queryset