import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if city is None or str(city).strip() == "":
            raise ValueError("City cannot be empty.")
        if street is None or str(street).strip() == "":
            raise ValueError("Street cannot be empty.")
        if building_number <= 0:
            raise ValueError("Building number must be greater than 0.")
        self.city = str(city).strip()
        self.street = str(street).strip()
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if tracking_code is None or str(tracking_code).strip() == "":
            raise ValueError("Tracking code cannot be empty.")
        self.__tracking_code = str(tracking_code).strip()
        self.description = description
        self.weight = weight
        self.__delivery_fee = 0
        self.update_delivery_fee(delivery_fee)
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
        value = float(value)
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
        if value is None:
            raise ValueError("Destination/Delivery address is required.")
        self.__destination = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        new_fee = float(new_fee)
        if new_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__set_delivery_fee(new_fee)

    def print_shipment(self):
        print("Tracking Code :", self.tracking_code)
        print("Description :", self.description)
        print("Weight :", f"{self.weight:g}", "KG")
        print("Delivery Fee :", f"{self.delivery_fee:g}", "EGP")
        print("Destination Address :", self.destination.get_full_address())
        print("Estimated Cost :", f"{self.estimated_cost:g}", "EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("\nStandard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = value

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    def print_shipment(self):
        print("\nExpress Shipment")
        print("Tracking Code :", self.tracking_code)
        print("Description :", self.description)
        print("Weight :", f"{self.weight:g}", "KG")
        print("Delivery Fee :", f"{self.delivery_fee:g}", "EGP")
        print("Extra Fee :", f"{self.extra_fee:g}", "EGP")
        print("Destination Address :", self.destination.get_full_address())
        print("Estimated Cost :", f"{self.estimated_cost:g}", "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = str(value).strip()

    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = value

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    def print_shipment(self):
        print("\nInternational Shipment")
        print("Tracking Code :", self.tracking_code)
        print("Description :", self.description)
        print("Weight :", f"{self.weight:g}", "KG")
        print("Delivery Fee :", f"{self.delivery_fee:g}", "EGP")
        print("Destination Country :", self.destination_country)
        print("Customs Fee :", f"{self.customs_fee:g}", "EGP")
        print("Destination Address :", self.destination.get_full_address())
        print("Estimated Cost :", f"{self.estimated_cost:g}", "EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        if center_name is None or str(center_name).strip() == "":
            raise ValueError("Center name cannot be empty.")
        self.center_name = str(center_name).strip()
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

    def remove_shipment(self, code):
        for i, shipment in enumerate(self.__shipments):
            if shipment is not None and shipment.tracking_code == code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("\n" + "=" * 45)
        print("Delivery Center :", self.center_name)
        print("=" * 45)
        found_any = False
        for shipment in self.__shipments:
            if shipment is not None:
                shipment.print_shipment()
                print("-" * 45)
                found_any = True
        if not found_any:
            print("No shipments in this delivery center.")


def read_common_shipment_data(number):
    print(f"\nEnter Shipment {number} Data")
    tracking_code = input("Tracking Code: ").strip()
    description = input("Description: ").strip()
    weight = float(input("Weight (KG): "))
    delivery_fee = float(input("Delivery Fee (EGP): "))
    city = input("City: ").strip()
    street = input("Street: ").strip()
    building_number = int(input("Building Number: "))
    address = DeliveryAddress(city, street, building_number)
    return tracking_code, description, weight, delivery_fee, address


def read_standard_shipment():
    while True:
        try:
            data = read_common_shipment_data(1)
            return StandardShipment(*data)
        except ValueError as error:
            print("Invalid data:", error)
            print("Please enter this shipment again.")


def read_express_shipment():
    while True:
        try:
            data = read_common_shipment_data(2)
            extra_fee = float(input("Extra Fee (EGP): "))
            return ExpressShipment(*data, extra_fee)
        except ValueError as error:
            print("Invalid data:", error)
            print("Please enter this shipment again.")


def read_international_shipment():
    while True:
        try:
            data = read_common_shipment_data(3)
            country = input("Destination Country: ").strip()
            customs_fee = float(input("Customs Fee (EGP): "))
            return InternationalShipment(*data, country, customs_fee)
        except ValueError as error:
            print("Invalid data:", error)
            print("Please enter this shipment again.")


def main():
    while True:
        try:
            center_name = input("Enter Delivery Center Name: ").strip()
            center = DeliveryCenter(center_name)
            break
        except ValueError as error:
            print("Invalid data:", error)

    shipments = [
        read_standard_shipment(),
        read_express_shipment(),
        read_international_shipment()
    ]

    for shipment in shipments:
        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")

    center.print_all_shipments()

    code = input("\nEnter a tracking code to search: ").strip()
    found = center.find_by_tracking_code(code)
    if found is not None:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment not found.")

    code_to_remove = input("\nEnter a tracking code to remove: ").strip()
    if center.remove_shipment(code_to_remove):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found. Nothing was removed.")

    print("\n--- Remaining Shipments ---")
    center.print_all_shipments()

    # Keep the Assignment 01 shallow-copy demonstration.
    print("\n--- DeliveryAddress Copy Behavior ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    copied = copy.copy(original)
    copied.city = "Alexandria"
    copied.street = "Corniche Street"
    copied.building_number = 25
    print("Original:", original.get_full_address())
    print("Copy :", copied.get_full_address())


if __name__ == "__main__":
    main()
