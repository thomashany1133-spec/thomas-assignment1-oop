import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.__delivery_fee = delivery_fee
        self.destination = destination

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = str(value).strip()

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    @property
    def delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        self.__delivery_fee = value

    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        self.__destination = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def print_shipment(self):
        print("Tracking Code  :", self.tracking_code)
        print("Description    :", self.description)
        print("Weight         :", self.weight, "KG")
        print("Delivery Fee   :", self.delivery_fee, "EGP")
        print("Destination    :", self.destination.get_full_address())
        print("Estimated Cost :", self.estimated_cost, "EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 10

    def __init__(self):
        self.__shipments = [None] * self.MAX_SHIPMENTS

    def __getitem__(self, index):
        if 0 <= index < len(self.__shipments):
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < len(self.__shipments):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_by_tracking_code(self, code):
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code == code:
                return shipment
        return None


def read_shipment(number):
    print("\nEnter Shipment", number, "Data")

    while True:
        try:
            tracking_code = input("Tracking Code: ").strip()
            description = input("Description: ").strip()
            weight = float(input("Weight: "))
            delivery_fee = float(input("Delivery Fee: "))
            city = input("City: ").strip()
            street = input("Street: ").strip()
            building_number = int(input("Building Number: "))

            address = DeliveryAddress(city, street, building_number)
            return Shipment(
                tracking_code, description, weight, delivery_fee, address
            )

        except ValueError as error:
            print("Invalid data:", error)
            print("Please enter the shipment data again.")


def main():
    center = DeliveryCenter()

    # Read and add three shipments
    for i in range(1, 4):
        shipment = read_shipment(i)

        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")

    # Print the three shipments using the indexer
    print("\n--- All Shipments ---")
    for i in range(3):
        print("\nShipment", i + 1)
        center[i].print_shipment()

    # Search for a shipment
    code = input("\nEnter a tracking code to search: ").strip()
    found = center.find_by_tracking_code(code)

    if found is not None:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment not found.")

    # Demonstrate DeliveryAddress copy behavior
    print("\n--- DeliveryAddress Copy Behavior ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    copied = copy.copy(original)

    copied.city = "Alexandria"
    copied.street = "Corniche Street"
    copied.building_number = 25

    print("Original:", original.get_full_address())
    print("Copy    :", copied.get_full_address())


if __name__ == "__main__":
    main()
