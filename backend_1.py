class Appointment:
    """Запись клиента к мастеру на услугу."""

    def __init__(
        self,
        appointment_id: int,
        client_name: str,
        master_id: int,
        service_id: int,
        time: str,
    ):
        # Валидация: объект нельзя создать с пустыми полями
        self._validate(client_name, master_id, service_id, time)

        self.id = appointment_id
        self.client_name = client_name.strip()
        self.master_id = master_id
        self.service_id = service_id
        self.time = time

    @staticmethod
    def _validate(client_name, master_id, service_id, time):
        if not client_name or not client_name.strip():
            raise ValueError("client_name не может быть пустым")
        if not master_id:
            raise ValueError("master_id не может быть пустым")
        if not service_id:
            raise ValueError("service_id не может быть пустым")
        if not time or not time.strip():
            raise ValueError("time не может быть пустым")
        if not Appointment._is_working_hours(time):
            raise ValueError("Время должно быть в рабочих часах: 08:00–20:00")

    @staticmethod
    def _is_working_hours(time: str) -> bool:
        """08:00 ≤ time ≤ 20:00 (границы включительно, но 20:01 уже нельзя)."""
        try:
            parts = time.strip().split(":")
            if len(parts) != 2:
                return False
            hours, minutes = int(parts[0]), int(parts[1])
        except (ValueError, AttributeError):
            return False

        if not (0 <= hours <= 23 and 0 <= minutes < 60):
            return False
        if hours < 8 or hours > 20:
            return False
        if hours == 20 and minutes > 0:
            return False
        return True

    def __repr__(self) -> str:
        return (
            f"Appointment(id={self.id}, client_name={self.client_name!r}, "
            f"master_id={self.master_id}, service_id={self.service_id}, "
            f"time={self.time!r})"
        )

appointments: list[Appointment] = []

def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str,
) -> Appointment | None:
    master = get_master(master_id)
    service = get_service(service_id)
    if master is None or service is None:
        return None

    try:
        appointment = Appointment(
            appointment_id=len(appointments) + 1,
            client_name=client_name,
            master_id=master.master_id,
            service_id=service.service_id,
            time=time,
        )
    except ValueError:
        return None

    appointments.append(appointment)
    return appointment


class Master:
    def __init__(self, master_id: int, name: str):
        self.master_id = master_id
        self.name = name


class Service:
    def __init__(self, service_id: int, name: str):
        self.service_id = service_id
        self.name = name


_masters = {1: Master(1, "Мастер 1"), 2: Master(2, "Мастер 2")}
_services = {1: Service(1, "Стрижка")}

def get_master(master_id: int) -> Master | None:
    return _masters.get(master_id)

def get_service(service_id: int) -> Service | None:
    return _services.get(service_id)


# ---------- Проверка 1 (Задания 1 и 2) ----------
appointments.clear()

first_appointment = create_appointment("Иванова А.А.", 1, 1, "10:00")
second_appointment = create_appointment("Петрова А.А.", 1, 1, "11:00")

print("Список записей:")
for appointment in appointments:
    print(appointment.client_name, appointment.time)


# ---------- Проверка 2 (Задание 1): пустое имя ----------
appointments.clear()
no_correct = create_appointment("", 1, 1, "12:00")
print(appointments)      


# ---------- Проверка 2 (Задание 2): время вне рабочих часов ----------
appointments.clear()
no_correct = create_appointment("Сидорова А.А.", 1, 1, "00:00")
print(appointments)  