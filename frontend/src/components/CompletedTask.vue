<template>
  <!-- 已完成任务卡片 -->
  <div class="completed-task">
    <div class="task-header">
      <div class="completed-badge">
        <span class="check-icon">✓</span>
      </div>
      <button class="delete-btn" @click="handleDelete" title="删除">
        ×
      </button>
    </div>

    <h3 class="task-title">{{ task.title }}</h3>

    <p v-if="task.description" class="task-description">
      {{ task.description }}
    </p>

    <!-- 完成结果 -->
    <div v-if="task.result" class="result-section">
      <div class="result-label">完成结果</div>
      <p class="result-text">{{ task.result }}</p>
    </div>

    <div v-if="task.completed_at" class="completed-time">
      完成于 {{ formatTime(task.completed_at) }}
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  task: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['delete'])

function formatTime(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

function handleDelete() {
  if (confirm('确定要删除这个已完成的任务吗？')) {
    emit('delete', props.task.id)
  }
}
</script>

<style scoped>
/* ====== 已完成任务卡片 ====== */
.completed-task {
  background: #f9fafb;
  border-radius: var(--border-radius);
  padding: var(--spacing-md);
  border-left: 3px solid var(--gray-completed);
  transition: all var(--transition-normal);
}

.completed-task:hover {
  background: #f3f4f6;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--spacing-sm);
}

.completed-badge {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--gray-completed);
  display: flex;
  align-items: center;
  justify-content: center;
}

.check-icon {
  color: white;
  font-size: 0.8rem;
  font-weight: bold;
}

.delete-btn {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: transparent;
  color: var(--text-muted);
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: all var(--transition-normal);
}

.completed-task:hover .delete-btn {
  opacity: 1;
}

.delete-btn:hover {
  background: #fee2e2;
  color: var(--red-urgent);
}

.task-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 0.95rem;
  font-weight: 500;
  color: var(--text-muted);
  text-decoration: line-through;
  margin-bottom: var(--spacing-xs);
}

.task-description {
  font-size: 0.85rem;
  color: var(--text-muted);
  line-height: 1.4;
  margin-bottom: var(--spacing-sm);
}

/* ====== 完成结果 ====== */
.result-section {
  background: white;
  border-radius: 8px;
  padding: var(--spacing-sm) var(--spacing-md);
  margin-bottom: var(--spacing-sm);
}

.result-label {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-muted);
  margin-bottom: 4px;
}

.result-text {
  font-size: 0.85rem;
  color: var(--text-primary);
  line-height: 1.4;
}

.completed-time {
  font-size: 0.75rem;
  color: var(--text-muted);
}
</style>