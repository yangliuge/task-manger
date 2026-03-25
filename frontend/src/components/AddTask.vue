<template>
  <!-- 新增任务按钮/卡片 -->
  <div class="add-task-card" @click="showModal = true">
    <div class="add-icon">+</div>
    <p class="add-text">新增任务</p>

    <!-- 新增任务弹窗 -->
    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal-content scale-in">
        <div class="modal-header">
          <h3 class="modal-title">新建任务</h3>
          <button class="close-btn" @click.stop="showModal = false">×</button>
        </div>

        <form @submit.prevent="handleSubmit" class="task-form">
          <!-- 任务标题 -->
          <div class="form-group">
            <label class="form-label">任务标题 <span class="required">*</span></label>
            <input
              v-model="form.title"
              type="text"
              class="form-input"
              placeholder="请输入任务标题"
              required
            />
          </div>

          <!-- 任务描述 -->
          <div class="form-group">
            <label class="form-label">任务描述</label>
            <textarea
              v-model="form.description"
              class="form-textarea"
              placeholder="请输入任务描述（可选）"
              rows="3"
            ></textarea>
          </div>

          <!-- 状态选择 -->
          <div class="form-group">
            <label class="form-label">优先级设置</label>
            <div class="status-options">
              <button
                type="button"
                class="status-option"
                :class="{ active: form.is_urgent }"
                @click="form.is_urgent = !form.is_urgent"
              >
                <span class="option-icon">⚡</span>
                <span class="option-text">加急</span>
              </button>

              <button
                type="button"
                class="status-option"
                :class="{ active: form.is_important }"
                @click="form.is_important = !form.is_important"
              >
                <span class="option-icon">⭐</span>
                <span class="option-text">重要</span>
              </button>
            </div>
          </div>

          <!-- 提交按钮 -->
          <div class="form-actions">
            <button type="button" class="btn-cancel" @click="showModal = false">
              取消
            </button>
            <button type="submit" class="btn-submit" :disabled="!form.title.trim()">
              创建任务
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'

const emit = defineEmits(['task-created'])

const showModal = ref(false)

const form = reactive({
  title: '',
  description: '',
  is_urgent: false,
  is_important: false
})

async function handleSubmit() {
  if (!form.title.trim()) return

  try {
    const response = await fetch('/api/tasks', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title: form.title.trim(),
        description: form.description.trim() || null,
        is_urgent: form.is_urgent,
        is_important: form.is_important
      })
    })

    if (response.ok) {
      // 重置表单
      form.title = ''
      form.description = ''
      form.is_urgent = false
      form.is_important = false
      showModal.value = false

      // 通知父组件
      emit('task-created')
    }
  } catch (error) {
    console.error('创建任务失败:', error)
    alert('创建任务失败，请重试')
  }
}
</script>

<style scoped>
/* ====== 新增任务卡片 ====== */
.add-task-card {
  background: var(--card-bg);
  border: 2px dashed #d1d5db;
  border-radius: var(--border-radius-lg);
  padding: var(--spacing-xl);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--transition-normal);
  min-height: 200px;
}

.add-task-card:hover {
  border-color: var(--text-secondary);
  background: #f9fafb;
}

.add-task-card:hover .add-icon {
  transform: scale(1.1);
  color: var(--text-primary);
}

.add-icon {
  font-size: 3rem;
  font-weight: 300;
  color: var(--text-muted);
  transition: all var(--transition-normal);
  line-height: 1;
}

.add-text {
  margin-top: var(--spacing-md);
  font-size: 1rem;
  color: var(--text-muted);
  font-weight: 500;
}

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
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: var(--shadow-lg);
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
  font-size: 1.25rem;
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
}

.close-btn:hover {
  background: #f3f4f6;
  color: var(--text-primary);
}

/* ====== 表单 ====== */
.task-form {
  padding: var(--spacing-lg);
}

.form-group {
  margin-bottom: var(--spacing-lg);
}

.form-label {
  display: block;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-primary);
  margin-bottom: var(--spacing-sm);
}

.required {
  color: var(--red-urgent);
}

.form-input,
.form-textarea {
  width: 100%;
  padding: var(--spacing-md);
  border: 1px solid #e5e7eb;
  border-radius: var(--border-radius);
  font-size: 1rem;
  transition: all var(--transition-normal);
}

.form-input:focus,
.form-textarea:focus {
  border-color: var(--text-primary);
  box-shadow: 0 0 0 3px rgba(0, 0, 0, 0.05);
}

.form-textarea {
  resize: vertical;
  min-height: 80px;
}

/* ====== 状态选项 ====== */
.status-options {
  display: flex;
  gap: var(--spacing-md);
}

.status-option {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-sm);
  padding: var(--spacing-md);
  border: 2px solid #e5e7eb;
  border-radius: var(--border-radius);
  background: white;
  font-size: 0.95rem;
  font-weight: 500;
  color: var(--text-secondary);
  transition: all var(--transition-normal);
}

.status-option:hover {
  border-color: #d1d5db;
}

.status-option.active {
  border-color: transparent;
  color: white;
}

.status-option.active:first-child {
  background: var(--red-urgent);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.status-option.active:last-child {
  background: var(--orange-important);
  box-shadow: 0 4px 12px rgba(249, 115, 22, 0.3);
}

.option-icon {
  font-size: 1.1rem;
}

/* ====== 表单操作 ====== */
.form-actions {
  display: flex;
  gap: var(--spacing-md);
  margin-top: var(--spacing-lg);
}

.btn-cancel,
.btn-submit {
  flex: 1;
  padding: var(--spacing-md);
  border-radius: var(--border-radius);
  font-size: 1rem;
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

.btn-submit {
  background: var(--text-primary);
  color: white;
}

.btn-submit:hover:not(:disabled) {
  background: #111827;
}

.btn-submit:disabled {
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