import { createRouter, createWebHistory } from 'vue-router';
import CarComponent from '../components/CarComponent.vue';
import CategoryComponent from '../components/CategoryComponent.vue';
import BookingComponent from '../components/BookingComponent.vue';
import PaymentComponent from '../components/PaymentComponent.vue';

const routes = [
  { path: '/', redirect: '/cars' },
  { path: '/cars', component: CarComponent },
  { path: '/categories', component: CategoryComponent },
  { path: '/bookings', component: BookingComponent },
  { path: '/payments', component: PaymentComponent },
  { path: '/admin', redirect: '/admin' },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
