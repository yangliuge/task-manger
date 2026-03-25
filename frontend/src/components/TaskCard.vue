<template>
  <!-- 任务卡片 -->
  <div
    class="task-card"
    :class="[colorClass, { 'is-completed': task.is_completed }]"
    @click="handleClick"
  >
    <!-- 卡片头部：状态按钮 -->
    <div class="card-header">
      <div class="status-buttons">
        <!-- 加急按钮 -->
        <button
          class="status-btn urgent-btn"
          :class="{ active: task.is_urgent }"
          @click.stop="toggleUrgent"
          title="加急"
        >
          <span class="btn-icon">⚡</span>
          <span class="btn-label">加急</span>
        </button>

        <!-- 重要按钮 -->
        <button
          class="status-btn important-btn"
          :class="{ active: task.is_important }"
          @click.stop="toggleImportant"
          title="重要"
        >
          <span class="btn-icon">⭐</span>
          <span class="btn-label">重要</span>
        </button>
      </div>

      <!-- 删除按钮 -->
      <button
        class="delete-btn"
        @click.stop="handleDelete"
        title="删除任务"
      >
        ×
      </button>
    </div>

    <!-- 卡片内容 -->
    <div class="card-content">
      <h3 class="task-title">{{ task.title }}</h3>
      <p v-if="task.description" class="task-description">
        {{ task.description }}
      </p>
    </div>

    <!-- 卡片底部：完成提示或完成结果 -->
    <div class="card-footer">
      <!-- 未完成：显示提示 -->
      <template v-if="!task.is_completed">
        <span class="click-hint">点击标记完成</span>
      </template>
      <!-- 已完成：显示完成结果 -->
      <template v-else>
        <div class="completed-info">
          <span class="completed-badge">✓ 已完成</span>
          <p v-if="task.result" class="result-text">{{ task.result }}</p>
        </div>
      </template>
    </div>

    <!-- 完成弹窗 - 使用 Teleport 传送到 body -->
    <Teleport to="body">
      <CompleteModal
        v-if="showCompleteModal"
        :task-title="task.title"
        @confirm="confirmComplete"
        @cancel="showCompleteModal = false"
      />
    </Teleport>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import CompleteModal from './CompleteModal.vue'

const props = defineProps({
  task: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['complete', 'update', 'delete'])

// 弹窗状态
const showCompleteModal = ref(false)

// 颜色类计算
const colorClass = computed(() => {
  if (props.task.is_completed) return 'completed'
  if (props.task.is_urgent && props.task.is_important) return 'color-red'
  if (!props.task.is_urgent && props.task.is_important) return 'color-orange'
  if (props.task.is_urgent && !props.task.is_important) return 'color-yellow'
  return 'color-green'
})

// 切换加急状态
function toggleUrgent() {
  emit('update', {
    ...props.task,
    is_urgent: !props.task.is_urgent
  })
}

// 切换重要状态
function toggleImportant() {
  emit('update', {
    ...props.task,
    is_important: !props.task.is_important
  })
}

// 点击卡片
function handleClick() {
  if (!props.task.is_completed) {
    showCompleteModal.value = true
  }
}

// 确认完成
function confirmComplete(result) {
  emit('complete', {
    ...props.task,
    result
  })
  showCompleteModal.value = false
}

// 删除任务
function handleDelete() {
  if (confirm('确定要删除这个任务吗？')) {
    emit('delete', props.task.id)
  }
}
</script>

<style scoped>
/* ====== 任务卡片样式 ====== */
.task-card {
  position: relative;
  background: var(--card-bg);
  border-radius: var(--border-radius-lg);
  padding: var(--spacing-lg);
  box-shadow: var(--shadow-md);
  cursor: pointer;
  transition: all var(--transition-normal);
  overflow: hidden;
  animation: fadeIn 0.3s ease forwards;
  /* 左边框颜色指示 */
  border-left: 4px solid transparent;
}

.task-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--green-normal);
  transition: all var(--transition-normal);
}

.task-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

/* 颜色变体 */
.task-card.color-red::before {
  background: var(--red-urgent);
}

.task-card.color-orange::before {
  background: var(--orange-important);
}

.task-card.color-yellow::before {
  background: var(--yellow-urgent);
}

.task-card.color-green::before {
  background: var(--green-normal);
}

/* 已完成状态 */
.task-card.is-completed {
  opacity: 0.7;
  background: #f9fafb;
  border-left-color: var(--gray-completed);
  cursor: default;
}

.task-card.is-completed:hover {
  transform: none;
  box-shadow: var(--shadow-md);
}

.task-card.is-completed::before {
  background: var(--gray-completed);
}

.task-card.is-completed .task-title {
  text-decoration: line-through;
  color: var(--text-muted);
}

.task-card.is-completed .task-description {
  color: var(--text-muted);
}

/* ====== 卡片头部 ====== */
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: var(--spacing-md);
}

.status-buttons {
  display: flex;
  gap: var(--spacing-sm);
}

.status-btn {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
  background: #f3f4f6;
  color: var(--text-secondary);
  transition: all var(--transition-normal);
}

.status-btn:hover {
  background: #e5e7eb;
  transform: scale(1.05);
}

.status-btn.active {
  color: white;
}

.urgent-btn.active {
  background: var(--red-urgent);
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.3);
}

.important-btn.active {
  background: var(--orange-important);
  box-shadow: 0 2px 8px rgba(249, 115, 22, 0.3);
}

/* 已完成时隐藏状态按钮 */
.task-card.is-completed .status-buttons {
  opacity: 0.5;
  pointer-events: none;
}

.btn-icon {
  font-size: 0.9rem;
}

.btn-label {
  font-size: 0.75rem;
}

/* ====== 删除按钮 ====== */
.delete-btn {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: transparent;
  color: var(--text-muted);
  font-size: 1.2rem;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: all var(--transition-normal);
}

.task-card:hover .delete-btn {
  opacity: 1;
}

.delete-btn:hover {
  background: #fee2e2;
  color: var(--red-urgent);
}

/* 已完成时始终显示删除按钮 */
.task-card.is-completed .delete-btn {
  opacity: 1;
}

/* ====== 卡片内容 ====== */
.card-content {
  margin-bottom: var(--spacing-md);
}

.task-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: var(--spacing-xs);
  line-height: 1.4;
  transition: all var(--transition-normal);
}

.task-description {
  font-size: 0.9rem;
  color: var(--text-secondary);
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  transition: all var(--transition-normal);
}

/* ====== 卡片底部 ====== */
.card-footer {
  padding-top: var(--spacing-sm);
  border-top: 1px solid #f3f4f6;
}

.click-hint {
  font-size: 0.8rem;
  color: var(--text-muted);
  transition: all var(--transition-normal);
}

.task-card:hover .click-hint {
  color: var(--text-secondary);
}

/* ====== 完成信息 ====== */
.completed-info {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
}

.completed-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--green-normal);
  background: rgba(34, 197, 94, 0.1);
  padding: 4px 10px;
  border-radius: 12px;
  width: fit-content;
}

.result-text {
  font-size: 0.85rem;
  color: var(--text-secondary);
  background: white;
  padding: var(--spacing-sm);
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  line-height: 1.4;
  margin: 0;
}

/* ====== 动画 ====== */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>