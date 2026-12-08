class Transform:


    #Remove Duplicate
    def deduplicate_devices(self, devices: list[dict]) -> list[dict]:

        unique_devices = {}

        for device in devices:
            device_id = device["device_id"]

            if device_id not in unique_devices:
                unique_devices[device_id] = device

        return list(unique_devices.values())





    #Validate Order
    def validate_orders(
            self,
            orders: list[dict],
            customers: list[dict]
    ) -> tuple[list[dict], list[dict]]:

        customer_dates = {
            customer["customer_id"]: customer["created_at"]
            for customer in customers
        }

        valid_orders = []
        rejected_orders =[]

        for order in orders:
            customer_id = order["customer_id"]

            if customer_id not in customer_dates:
                rejected_orders.append({
                    **order,
                    "rejection_reason": "customer not fount"
                })

            elif order["order_date"] < customer_dates[customer_id]:
                rejected_orders.append({
                    **order,
                    "rejection_reason":"Order before customer creation"
                })
            else:
                valid_orders.append(order)

        return valid_orders, rejected_orders



    #Valid Item in order
    def validate_order_items(
            self,
            order_items: list[dict],
            valid_orders: list[dict]
    ) -> tuple[list[dict], list[dict]]:

        valid_order_ids = {
            order["order_id"]
            for order in valid_orders
        }

        valid_items = []
        rejected_items = []

        for item in order_items:
                if item["order_id"] in valid_order_ids:
                    valid_items.append(item)
                else:
                    rejected_items.append({
                        **item,
                        "rejection_reason":"Invalid or rejected order"
                    })
        return valid_items, rejected_items

transform = Transform()
