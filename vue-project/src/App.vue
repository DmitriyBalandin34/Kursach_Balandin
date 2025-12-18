<template>
  <nav class="navbar navbar-expand navbar-light bg-light mb-3">
    <div class="container">
      <router-link class="navbar-brand" to="/">CarBooking</router-link>
      <div class="navbar-nav">
        <router-link class="nav-link" to="/cars">Машины</router-link>
        <router-link class="nav-link" to="/categories">Категории</router-link>
        <router-link class="nav-link" to="/bookings">Бронирования</router-link>
        <router-link class="nav-link" to="/payments">Платежи</router-link>
        <router-link class="nav-link" to="/admin">Админка2</router-link>
        <li> <a class ="dropdown-item" href="/admin">Админка</a></li>
      </div>
    </div>
  </nav>

  <div class="container">
    <router-view></router-view>
  </div>
</template>
