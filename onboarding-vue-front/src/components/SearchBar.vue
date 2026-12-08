<template>
  <label class="search-bar">
    <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
      <circle cx="8.8" cy="8.8" r="5.8" stroke="currentColor" stroke-width="1.5" />
      <path d="m13.2 13.2 4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" />
    </svg>
    <input
      type="search"
      :value="modelValue"
      :placeholder="placeholder"
      :aria-label="label"
      @input="emit('update:modelValue', ($event.target as HTMLInputElement).value)"
    />
    <span v-if="shortcut" class="search-shortcut">{{ shortcut }}</span>
  </label>
</template>

<script setup lang="ts">
withDefaults(
  defineProps<{
    modelValue?: string
    placeholder: string
    label: string
    shortcut?: string
  }>(),
  {
    modelValue: '',
    shortcut: undefined,
  },
)

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<style scoped>
.search-bar {
  min-height: 37px;
  margin-top: 1.2rem;
  padding: 0 0.6rem;
  display: flex;
  align-items: center;
  gap: 0.45rem;
  border: 1px solid #eceef4;
  border-radius: 8px;
  background: #fafbfe;
}

.search-bar svg {
  width: 16px;
  height: 16px;
  flex: 0 0 auto;
  color: #949db0;
}

.search-bar input {
  width: 100%;
  min-width: 0;
  padding: 0;
  color: #39445b;
  border: 0;
  outline: 0;
  background: transparent;
  font: inherit;
  font-size: 0.73rem;
}

.search-bar input::placeholder,
.search-shortcut {
  color: #9aa3b5;
}

.search-shortcut {
  margin-left: auto;
  white-space: nowrap;
}
</style>
