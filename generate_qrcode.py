from geopy.geocoders import Nominatim
import qrcode

def get_gps_location(address):
    geolocator = Nominatim(user_agent="myGeocoder")
    location = geolocator.geocode(address)

    if location:
        latitude = location.latitude
        longitude = location.longitude
        return latitude, longitude
    else:
        return None, None

def generate_qr_code(data, filename):
    qr = qrcode.make(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

# Example usage:
address = "1600 Amphitheatre Parkway, Mountain View, CA"
latitude, longitude = get_gps_location(address)

if latitude is not None and longitude is not None:
    gps_data = f"geo:{latitude},{longitude}"
    qr_filename = "gps_location_qr.png"
    generate_qr_code(gps_data, qr_filename)
    print(f"GPS Location stored in '{qr_filename}' as a QR code.")
else:
    print("Location not found.")