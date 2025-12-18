<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const categories = ref([]);
const categoryToAdd = ref({ name: "", description: "" });
const categoryToEdit = ref({});

async function fetchCategories() {
  const res = await axios.get("/api/categories/");
  categories.value = res.data;
}

onMounted(fetchCategories);

async function onCategoryAdd() {
  await axios.post("/api/categories/", { ...categoryToAdd.value });
  categoryToAdd.value = { name: "", description: "" };
  await fetchCategories();
}

async function onRemoveClick(category) {
  await axios.delete(`/api/categories/${category.id}/`);
  await fetchCategories();
}

function onCategoryEditClick(category) {
  categoryToEdit.value = { ...category };
}

async function onUpdateCategory() {
  await axios.put(`/api/categories/${categoryToEdit.value.id}/`, {
    ...categoryToEdit.value,
  });
  await fetchCategories();
}
</script>

<template>
  <div class="container py-3">
    <h3>Категории</h3>

    <form @submit.prevent.stop="onCategoryAdd" class="mb-4">
      <div class="row g-2 align-items-end">
        <div class="col">
          <div class="form-floating">
            <input v-model="categoryToAdd.name" class="form-control" required />
            <label>Название</label>
          </div>
        </div>
        <div class="col">
          <div class="form-floating">
            <input v-model="categoryToAdd.description" class="form-control" />
            <label>Описание</label>
          </div>
        </div>
        <div class="col-auto">
          <button class="btn btn-primary">Добавить</button>
        </div>
      </div>
    </form>

    <div v-for="cat in categories" :key="cat.id" class="p-2 border rounded d-flex justify-content-between align-items-center my-2">
      <div>
        <strong>{{ cat.name }}</strong> — {{ cat.description || "—" }}
      </div>
      <div>
        <button class="btn btn-success me-2"
                data-bs-toggle="modal"
                data-bs-target="#editCategoryModal"
                @click="onCategoryEditClick(cat)">
          Ред.
        </button>
        <button class="btn btn-danger" @click="onRemoveClick(cat)">Удалить</button>
      </div>
    </div>

    <!-- Edit Modal -->
    <div class="modal fade" id="editCategoryModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Редактировать категорию</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="form-floating mb-2">
              <input v-model="categoryToEdit.name" class="form-control" />
              <label>Название</label>
            </div>
            <div class="form-floating mb-2">
              <input v-model="categoryToEdit.description" class="form-control" />
              <label>Описание</label>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn btn-secondary" data-bs-dismiss="modal">Закрыть</button>
            <button class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdateCategory">Сохранить</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
