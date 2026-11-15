





class Seat:
    def __init__(self,seat_id,seat_number,student_name,monthly_fee,status):
        self.seat_id=seat_id
        self.seat_number=seat_number
        self.student_name=student_name
        self.monthly_fee=monthly_fee
        self.status=status


    def set_seat_id(self,seat_id):
        self.seat_id=seat_id

    def set_seat_number(self,seat_number):
        self.seat_number=seat_number

    def set_student_name(self,student_name):
        self.student_name=student_name    

    def set_monthly_fee(self,monthly_fee):
        self.monthly_fee=monthly_fee

    def set_status(self,status):
        self.status=status

    # getter

    def get_seat_id(self):
        return self.__seat_id
    def get_seat_number(self):
        return self.__seat_number
    def get_student_name(self):
        return self.student_name
    def get_monthly_fee(self):
        return self.monthly_fee
    def get_status(self):
        return self.status