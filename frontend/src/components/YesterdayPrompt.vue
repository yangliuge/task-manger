<template>
  <!-- 昨日任务提示弹窗 -->
  <div class="modal-overlay">
    <div class="modal-content scale-in">
      <div class="modal-header">
        <h3 class="modal-title">
          <span class="icon">📋</span>
          昨日待办任务
        </h3>
      </div>

      <div class="modal-body">
        <p class="prompt-text">
          您有 <strong>{{ tasks.length }}</strong> 个昨日未完成的任务
        </p>

        <div class="tasks-list">
          <div
            v-for="task in tasks"
            :key="task.id"
            class="task-item"
            :class="{ selected: selectedTasks.includes(task.id) }"
            @click="toggleTask(task.id)"
          >
            <div class="checkbox">
              <span v-if="selectedTasks.includes(task.id)">✓</span>
            </div>
            <div class="task-info">
              <span class="task-title">{{ task.title }}</span>
              <span class="task-tags">
                <span v-if="task.is_urgent" class="tag urgent">⚡加急</span>
                <span v-if="task.is_important" class="tag important">⭐重要</span>
              </span>
            </div>
          </div>
        </div>

        <div class="action-hints">
          <button class="hint-btn" @click="selectAll">全选</button>
          <button class="hint-btn" @click="selectNone">清空</button>
        </div>
      </div>

      <div class="modal-footer">
        <button class="btn-skip" @click="$emit('dismiss')">跳过</button>
        <button
          class="btn-carry"
          :disabled="selectedTasks.length === 0"
          @click="handleCarryOver"
        >
          启用到今天 ({{ selectedTasks.length }})
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const props = defineProps({
  tasks: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['carry-over', 'dismiss'])

const selectedTasks = ref(props.tasks.map(t => t.id))

function toggleTask(taskId) {
  const index = selectedTasks.value.indexOf(taskId)
  if (index > -1) {
    selectedTasks.value.splice(index, 1)
  } else {
    selectedTasks.value.push(taskId)
  }
}

function selectAll() {
  selectedTasks.value = props.tasks.map(t => t.id)
}

function selectNone() {
  selectedTasks.value = []
}

function handleCarryOver() {
  if (selectedTasks.value.length > 0) {
    emit('carry-over', selectedTasks.value)
  }
}
</script>

<style scoped>
/* ====== 弹窗遮罩 ====== */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.2s ease;
}

/* ====== 弹窗内容 ====== */
.modal-content {
  background: var(--card-bg);
  border-radius: var(--border-radius-lg);
  width: 90%;
  max-width: 480px;
  max-height: 80vh;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-lg);
}

.modal-header {
  padding: var(--spacing-lg);
  border-bottom: 1px solid #f3f4f6;
}

.modal-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.2rem;
  font-weight: 600;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
}

.icon {
  font-size: 1.3rem;
}

/* ====== 弹窗主体 ====== */
.modal-body {
  flex: 1;
  padding: var(--spacing-lg);
  overflow-y: auto;
}

.prompt-text {
  font-size: 0.95rem;
  color: var(--text-secondary);
  margin-bottom: var(--spacing-md);
}

.prompt-text strong {
  color: var(--text-primary);
  font-weight: 600;
}

/* ====== 任务列表 ====== */
.tasks-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-sm);
  margin-bottom: var(--spacing-md);
}

.task-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-md);
  background: #f9fafb;
  border-radius: var(--border-radius);
  cursor: pointer;
  transition: all var(--transition-normal);
  border: 2px solid transparent;
}

.task-item:hover {
  background: #f3f4f6;
}

.task-item.selected {
  background: #fef3c7;
  border-color: var(--yellow-urgent);
}

.checkbox {
  width: 22px;
  height: 22px;
  border-radius: 6px;
  border: 2px solid #d1d5db;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  font-weight: bold;
  color: white;
  transition: all var(--transition-normal);
  flex-shrink: 0;
}

.task-item.selected .checkbox {
  background: var(--yellow-urgent);
  border-color: var(--yellow-urgent);
}

.task-info {
  flex: 1;
  min-width: 0;
}

.task-title {
  font-size: 0.95rem;
  font-weight: 500;
  color: var(--text-primary);
  display: block;
  margin-bottom: 4px;
}

.task-tags {
  display: flex;
  gap: var(--spacing-xs);
}

.tag {
  font-size: 0.7rem;
  padding: 2px 8px;
  border-radius: 10px;
  font-weight: 500;
}

.tag.urgent {
  background: rgba(239, 68, 68, 0.1);
  color: var(--red-urgent);
}

.tag.important {
  background: rgba(249, 115, 22, 0.1);
  color: var(--orange-important);
}

/* ====== 操作提示 ====== */
.action-hints {
  display: flex;
  gap: var(--spacing-sm);
}

.hint-btn {
  padding: 6px 12px;
  font-size: 0.8rem;
  color: var(--text-muted);
  background: transparent;
}

.hint-btn:hover {
  color: var(--text-primary);
  text-decoration: underline;
}

/* ====== 弹窗底部 ====== */
.modal-footer {
  display: flex;
  gap: var(--spacing-md);
  padding: var(--spacing-lg);
  border-top: 1px solid #f3f4f6;
}

.btn-skip,
.btn-carry {
  flex: 1;
  padding: var(--spacing-md);
  border-radius: var(--border-radius);
  font-size: 0.95rem;
  font-weight: 500;
}

.btn-skip {
  background: #f3f4f6;
  color: var(--text-secondary);
}

.btn-skip:hover {
  background: #e5e7eb;
}

.btn-carry {
  background: var(--yellow-urgent);
  color: var(--text-primary);
}

.btn-carry:hover:not(:disabled) {
  background: #eab308;
}

.btn-carry:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* ====== 动画 ====== */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.scale-in {
  animation: scaleIn 0.2s ease forwards;
}
</style>