<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

// список машин
const cars = ref([]);

// список категорий (как groups в примере)
const categories = ref([]);
const categoriesById = ref({});

// переменная для формы добавления
const carToAdd = ref({
  brand: "",
  model: "",
  year: "",
  number_plate: "",
  category: null,
  is_available: true,
});

// переменная для редактирования
const carToEdit = ref({});

// ------------------------------------
// Загрузка данных
// ------------------------------------
async function fetchCars() {
  const res = await axios.get("/api/cars/");
  cars.value = res.data;
}

async function fetchCategories() {
  const res = await axios.get("/api/categories/");
  categories.value = res.data;

  // словарь для быстрого доступа к категориям
  categoriesById.value = Object.fromEntries(
    res.data.map((c) => [c.id, c])
  );
}

onMounted(() => {
  fetchCars();
  fetchCategories();
});

// ------------------------------------
// ДОБАВЛЕНИЕ МАШИНЫ
// ------------------------------------
async function onCarAdd() {
  await axios.post("/api/cars/", {
    ...carToAdd.value,
  });

  // очищаем поля
  carToAdd.value = {
    brand: "",
    model: "",
    year: "",
    number_plate: "",
    category: null,
    is_available: true,
  };

  await fetchCars();
}

// ------------------------------------
// УДАЛЕНИЕ МАШИНЫ
// ------------------------------------
async function onRemoveClick(car) {
  await axios.delete(`/api/cars/${car.id}/`);
  await fetchCars();
}

// ------------------------------------
// РЕДАКТИРОВАНИЕ МАШИНЫ
// ------------------------------------
async function onCarEditClick(car) {
  carToEdit.value = { ...car };
}

// сохранить изменения
async function onUpdateCar() {
  await axios.put(`/api/cars/${carToEdit.value.id}/`, {
    ...carToEdit.value,
  });

  await fetchCars();
}
</script>

<template>
  <div class="container py-3">

    <!-- --------------------------------------------------------- -->
    <!-- ФОРМА ДОБАВЛЕНИЯ МАШИНЫ -->
    <!-- --------------------------------------------------------- -->

    <h3>Добавить автомобиль</h3>

    <form @submit.prevent.stop="onCarAdd" class="mb-4">
      <div class="row g-2">

        <div class="col">
          <div class="form-floating">
            <input type="text" v-model="carToAdd.brand" class="form-control" required />
            <label>Бренд</label>
          </div>
        </div>

        <div class="col">
          <div class="form-floating">
            <input type="text" v-model="carToAdd.model" class="form-control" required />
            <label>Модель</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input type="number" v-model="carToAdd.year" class="form-control" required />
            <label>Год</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <input type="text" v-model="carToAdd.number_plate" class="form-control" required />
            <label>Номер</label>
          </div>
        </div>

        <div class="col-auto">
          <div class="form-floating">
            <select class="form-select" v-model="carToAdd.category" required>
              <option :value="c.id" v-for="c in categories" :key="c.id">
                {{ c.name }}
              </option>
            </select>
            <label>Категория</label>
          </div>
        </div>

        <div class="col-auto">
          <button class="btn btn-primary mt-2">
            Добавить
          </button>
        </div>

      </div>
    </form>


    <!-- --------------------------------------------------------- -->
    <!-- СПИСОК МАШИН -->
    <!-- --------------------------------------------------------- -->

    <h3>Список автомобилей</h3>

    <div v-for="car in cars" :key="car.id" class="p-2 border rounded d-flex justify-content-between align-items-center my-2">

      <div>
        <strong>{{ car.brand }} {{ car.model }}</strong> —
        {{ car.number_plate }} /
        {{ categoriesById[car.category]?.name || "(нет категории)" }}
      </div>

      <div>
        <!-- КНОПКА РЕДАКТИРОВАНИЯ -->
        <button
          class="btn btn-success me-2"
          data-bs-toggle="modal"
          data-bs-target="#editCarModal"
          @click="onCarEditClick(car)"
        >
          <i class="bi bi-pen-fill"></i>
        </button>

        <!-- КНОПКА УДАЛЕНИЯ -->
        <button class="btn btn-danger" @click="onRemoveClick(car)">
          <i class="bi bi-x"></i>
        </button>
      </div>

    </div>


    <!-- --------------------------------------------------------- -->
    <!-- МОДАЛЬНОЕ ОКНО РЕДАКТИРОВАНИЯ -->
    <!-- --------------------------------------------------------- -->

    <div class="modal fade" id="editCarModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">

          <div class="modal-header">
            <h5 class="modal-title">Редактировать автомобиль</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>

          <div class="modal-body">

            <div class="form-floating mb-2">
              <input type="text" class="form-control" v-model="carToEdit.brand" />
              <label>Бренд</label>
            </div>

            <div class="form-floating mb-2">
              <input type="text" class="form-control" v-model="carToEdit.model" />
              <label>Модель</label>
            </div>

            <div class="form-floating mb-2">
              <input type="number" class="form-control" v-model="carToEdit.year" />
              <label>Год</label>
            </div>

            <div class="form-floating mb-2">
              <input type="text" class="form-control" v-model="carToEdit.number_plate" />
              <label>Гос. номер</label>
            </div>

            <div class="form-floating mb-2">
              <select class="form-select" v-model="carToEdit.category">
                <option :value="c.id" v-for="c in categories">
                  {{ c.name }}
                </option>
              </select>
              <label>Категория</label>
            </div>

          </div>

          <div class="modal-footer">
            <button class="btn btn-secondary" data-bs-dismiss="modal">Закрыть</button>
            <button class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdateCar">
              Сохранить
            </button>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>
