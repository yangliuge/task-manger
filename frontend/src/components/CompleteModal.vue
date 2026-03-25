<template>
  <!-- 完成弹窗 -->
  <div class="modal-overlay" @click.self="$emit('cancel')">
    <div class="modal-content scale-in">
      <div class="modal-header">
        <h3 class="modal-title">标记完成</h3>
        <button class="close-btn" @click="$emit('cancel')" type="button">×</button>
      </div>

      <form @submit.prevent="handleSubmit" class="complete-form">
        <!-- 显示任务标题 -->
        <div class="task-info">
          <span class="task-label">任务：</span>
          <span class="task-title-text">{{ taskTitle }}</span>
        </div>

        <p class="modal-hint">请填写任务完成结果（可选）</p>

        <textarea
          v-model="result"
          class="result-input"
          placeholder="记录一下完成的结果或心得..."
          rows="4"
          ref="inputRef"
        ></textarea>

        <div class="form-actions">
          <button type="button" class="btn-cancel" @click="$emit('cancel')">
            取消
          </button>
          <button type="submit" class="btn-confirm">
            ✓ 确认完成
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'

const props = defineProps({
  taskTitle: {
    type: String,
    default: ''
  }
})

const emit = defineEmits(['confirm', 'cancel'])

const result = ref('')
const inputRef = ref(null)

// 自动聚焦输入框
onMounted(() => {
  nextTick(() => {
    if (inputRef.value) {
      inputRef.value.focus()
    }
  })
})

function handleSubmit() {
  emit('confirm', result.value.trim())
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
  z-index: 2000;
  animation: fadeIn 0.2s ease;
}

/* ====== 弹窗内容 ====== */
.modal-content {
  background: var(--card-bg);
  border-radius: var(--border-radius-lg);
  width: 90%;
  max-width: 420px;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: var(--spacing-lg);
  border-bottom: 1px solid #f3f4f6;
}

.modal-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.15rem;
  font-weight: 600;
  color: var(--text-primary);
}

.close-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: transparent;
  color: var(--text-muted);
  font-size: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition-normal);
}

.close-btn:hover {
  background: #f3f4f6;
  color: var(--text-primary);
}

/* ====== 表单 ====== */
.complete-form {
  padding: var(--spacing-lg);
}

/* 任务信息 */
.task-info {
  background: #f9fafb;
  border-radius: var(--border-radius);
  padding: var(--spacing-md);
  margin-bottom: var(--spacing-lg);
  border-left: 3px solid var(--green-normal);
}

.task-label {
  font-size: 0.8rem;
  color: var(--text-muted);
  display: block;
  margin-bottom: 4px;
}

.task-title-text {
  font-size: 1rem;
  font-weight: 500;
  color: var(--text-primary);
}

.modal-hint {
  font-size: 0.9rem;
  color: var(--text-secondary);
  margin-bottom: var(--spacing-md);
}

.result-input {
  width: 100%;
  padding: var(--spacing-md);
  border: 1px solid #e5e7eb;
  border-radius: var(--border-radius);
  font-size: 0.95rem;
  font-family: inherit;
  resize: vertical;
  min-height: 100px;
  transition: all var(--transition-normal);
  background: white;
}

.result-input:focus {
  border-color: var(--green-normal);
  box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  outline: none;
}

/* ====== 操作按钮 ====== */
.form-actions {
  display: flex;
  gap: var(--spacing-md);
  margin-top: var(--spacing-lg);
}

.btn-cancel,
.btn-confirm {
  flex: 1;
  padding: var(--spacing-md);
  border-radius: var(--border-radius);
  font-size: 0.95rem;
  font-weight: 500;
  transition: all var(--transition-normal);
}

.btn-cancel {
  background: #f3f4f6;
  color: var(--text-secondary);
}

.btn-cancel:hover {
  background: #e5e7eb;
}

.btn-confirm {
  background: var(--green-normal);
  color: white;
}

.btn-confirm:hover {
  background: #16a34a;
  transform: translateY(-1px);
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