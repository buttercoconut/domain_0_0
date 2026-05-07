<template>
  <div>
    <h2>Device List</h2>
    <ul>
      <li v-for="device in devices" :key="device.id">
        {{ device.hostname }} ({{ device.ip_address }}) - {{ device.vendor }} {{ device.model }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const devices = ref([])

onMounted(async () => {
  const response = await axios.get('http://localhost:8000/devices/')
  devices.value = response.data
})
</script>

<style scoped>
  h2 {
    margin-bottom: 1rem;
  }
</style>
