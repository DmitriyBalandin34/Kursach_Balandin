<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

// lists
const bookings = ref([]);
const cars = ref([]);
const users = ref([]); // если у тебя нет /api/users/ — можно убрать или заменить

// add/edit models
const bookingToAdd = ref({
  user: null,
  car: null,
  start_date: "",
  end_date: "",
  status: "active",
});
const bookingToEdit = ref({});

function toLocalDatetimeStr(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

async function fetchAll() {
  const [bRes, cRes, uRes] = await Promise.all([
    axios.get("/api/bookings/"),
    axios.get("/api/cars/"),
    axios.get("/api/users/").catch(() => ({ data: [] })),
  ]);
  bookings.value = bRes.data;
  cars.value = cRes.data;
  users.value = uRes.data || [];

  if (cars.value.length && bookingToAdd.value.car === null) bookingToAdd.value.car = cars.value[0].id;
  if (users.value.length && bookingToAdd.value.user === null) bookingToAdd.value.user = users.value[0].id;
}

onMounted(fetchAll);

// create
async function onBookingAdd() {
  const payload = {
    ...bookingToAdd.value,
    start_date: new Date(bookingToAdd.value.start_date).toISOString(),
    end_date: new Date(bookingToAdd.value.end_date).toISOString(),
  };
  await axios.post("/api/bookings/", payload);
  bookingToAdd.value = { user: users.value[0]?.id || null, car: cars.value[0]?.id || null, start_date: "", end_date: "", status: "active" };
  await fetchAll();
}

// delete
async function onRemoveClick(booking) {
  await axios.delete(`/api/bookings/${booking.id}/`);
  await fetchAll();
}

// edit
function onBookingEditClick(booking) {
  bookingToEdit.value = {
    id: booking.id,
    user: booking.user,
    car: booking.car,
    start_date: toLocalDatetimeStr(booking.start_date),
    end_date: toLocalDatetimeStr(booking.end_date),
    status: booking.status,
  };
}

async function onUpdateBooking() {
  const payload = {
    user: bookingToEdit.value.user,
    car: bookingToEdit.value.car,
    start_date: new Date(bookingToEdit.value.start_date).toISOString(),
    end_date: new Date(bookingToEdit.value.end_date).toISOString(),
    status: bookingToEdit.value.status,
  };
  await axios.put(`/api/bookings/${bookingToEdit.value.id}/`, payload);
  await fetchAll();
}
</script>

<template>
  <div class="container py-3">
    <h3>Бронирования</h3>

    <form @submit.prevent.stop="onBookingAdd" class="mb-4">
      <div class="row g-2 align-items-end">
        <div class="col-auto">
          <div class="form-floating">
            <select v-model="bookingToAdd.user" class="form-select" required>
              <option v-for="u in users" :value="u.id" :key="u.id">{{ u.username || u.email || u.id }}</option>
            </select>
            <label>Пользователь</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <select v-model="bookingToAdd.car" class="form-select" required>
              <option v-for="c in cars" :value="c.id" :key="c.id">{{ c.brand }} {{ c.model }} ({{ c.number_plate }})</option>
            </select>
            <label>Машина</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input type="datetime-local" v-model="bookingToAdd.start_date" class="form-control" required />
            <label>Начало</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input type="datetime-local" v-model="bookingToAdd.end_date" class="form-control" required />
            <label>Конец</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <select v-model="bookingToAdd.status" class="form-select">
              <option value="active">active</option>
              <option value="completed">completed</option>
              <option value="canceled">canceled</option>
            </select>
            <label>Статус</label>
          </div>
        </div>

        <div class="col-auto">
          <button class="btn btn-primary">Добавить</button>
        </div>
      </div>
    </form>

    <ul class="list-unstyled">
      <li v-for="b in bookings" :key="b.id" class="p-2 border rounded d-flex justify-content-between align-items-center my-2">
        <div>
          <strong>#{{ b.id }}</strong>
          — user: {{ b.user }}
          — car: {{ b.car }}
          — {{ b.start_date }} → {{ b.end_date }}
          — status: {{ b.status }}
        </div>
        <div>
          <button class="btn btn-success me-2"
                  data-bs-toggle="modal"
                  data-bs-target="#editBookingModal"
                  @click="onBookingEditClick(b)">
            Ред.
          </button>
          <button class="btn btn-danger" @click="onRemoveClick(b)">Удалить</button>
        </div>
      </li>
    </ul>

    <!-- Edit Modal -->
    <div class="modal fade" id="editBookingModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Редактировать бронирование</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-2">
              <div class="col-auto">
                <div class="form-floating">
                  <select v-model="bookingToEdit.user" class="form-select">
                    <option v-for="u in users" :value="u.id" :key="u.id">{{ u.username || u.email || u.id }}</option>
                  </select>
                  <label>Пользователь</label>
                </div>
              </div>

              <div class="col-auto">
                <div class="form-floating">
                  <select v-model="bookingToEdit.car" class="form-select">
                    <option v-for="c in cars" :value="c.id" :key="c.id">{{ c.brand }} {{ c.model }}</option>
                  </select>
                  <label>Машина</label>
                </div>
              </div>

              <div class="col-12">
                <div class="form-floating mb-2">
                  <input type="datetime-local" v-model="bookingToEdit.start_date" class="form-control" />
                  <label>Начало</label>
                </div>
                <div class="form-floating mb-2">
                  <input type="datetime-local" v-model="bookingToEdit.end_date" class="form-control" />
                  <label>Конец</label>
                </div>
                <div class="form-floating mb-2">
                  <select v-model="bookingToEdit.status" class="form-select">
                    <option value="active">active</option>
                    <option value="completed">completed</option>
                    <option value="canceled">canceled</option>
                  </select>
                  <label>Статус</label>
                </div>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn btn-secondary" data-bs-dismiss="modal">Закрыть</button>
            <button class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdateBooking">Сохранить</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
