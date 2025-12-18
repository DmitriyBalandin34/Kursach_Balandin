<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const payments = ref([]);
const bookings = ref([]);

const paymentToAdd = ref({
  booking: null,
  amount: 0,
  payment_method: "card",
});
const paymentToEdit = ref({});

async function fetchAll() {
  const [pRes, bRes] = await Promise.all([
    axios.get("/api/payments/"),
    axios.get("/api/bookings/"),
  ]);
  payments.value = pRes.data;
  bookings.value = bRes.data;
  if (bookings.value.length && paymentToAdd.value.booking === null) paymentToAdd.value.booking = bookings.value[0].id;
}

onMounted(fetchAll);

async function onPaymentAdd() {
  await axios.post("/api/payments/", { ...paymentToAdd.value });
  paymentToAdd.value = { booking: bookings.value[0]?.id || null, amount: 0, payment_method: "card" };
  await fetchAll();
}

async function onRemoveClick(payment) {
  await axios.delete(`/api/payments/${payment.id}/`);
  await fetchAll();
}

function onPaymentEditClick(payment) {
  paymentToEdit.value = { ...payment };
}

async function onUpdatePayment() {
  await axios.put(`/api/payments/${paymentToEdit.value.id}/`, { ...paymentToEdit.value });
  await fetchAll();
}
</script>

<template>
  <div class="container py-3">
    <h3>Платежи</h3>

    <form @submit.prevent.stop="onPaymentAdd" class="mb-4">
      <div class="row g-2 align-items-end">
        <div class="col-auto">
          <div class="form-floating">
            <select v-model="paymentToAdd.booking" class="form-select" required>
              <option v-for="b in bookings" :value="b.id" :key="b.id">#{{ b.id }} — car {{ b.car }}</option>
            </select>
            <label>Бронирование</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input type="number" step="0.01" v-model.number="paymentToAdd.amount" class="form-control" required />
            <label>Сумма</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input v-model="paymentToAdd.payment_method" class="form-control" />
            <label>Метод</label>
          </div>
        </div>

        <div class="col-auto">
          <button class="btn btn-primary">Добавить</button>
        </div>
      </div>
    </form>

    <div v-for="p in payments" :key="p.id" class="p-2 border rounded d-flex justify-content-between align-items-center my-2">
      <div>
        <strong>#{{ p.id }}</strong> — booking: {{ p.booking }} — {{ p.amount }} — {{ p.payment_method }}
      </div>
      <div>
        <button class="btn btn-success me-2" data-bs-toggle="modal" data-bs-target="#editPaymentModal" @click="onPaymentEditClick(p)">Ред.</button>
        <button class="btn btn-danger" @click="onRemoveClick(p)">Удалить</button>
      </div>
    </div>

    <!-- Edit modal -->
    <div class="modal fade" id="editPaymentModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Редактировать платёж</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="form-floating mb-2">
              <select v-model="paymentToEdit.booking" class="form-select">
                <option v-for="b in bookings" :value="b.id" :key="b.id">#{{ b.id }}</option>
              </select>
              <label>Бронирование</label>
            </div>
            <div class="form-floating mb-2">
              <input type="number" step="0.01" v-model.number="paymentToEdit.amount" class="form-control" />
              <label>Сумма</label>
            </div>
            <div class="form-floating mb-2">
              <input v-model="paymentToEdit.payment_method" class="form-control" />
              <label>Метод</label>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn btn-secondary" data-bs-dismiss="modal">Закрыть</button>
            <button class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdatePayment">Сохранить</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
