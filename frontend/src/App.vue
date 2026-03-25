<template>
  <div class="app-container">
    <!-- 顶部标题栏 -->
    <header class="header">
      <div class="header-content">
        <h1 class="app-title">任务管理器</h1>
        <div class="date-display">
          <span class="date-icon">📅</span>
          <span class="date-text">{{ currentDate }}</span>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="main-content">
      <!-- 昨日任务提示弹窗 -->
      <YesterdayPrompt
        v-if="showYesterdayPrompt"
        :tasks="yesterdayTasks"
        @carry-over="handleCarryOver"
        @dismiss="dismissYesterdayPrompt"
      />

      <!-- 任务列表 -->
      <section class="tasks-section">
        <div class="section-header">
          <h2 class="section-title">
            <span class="title-icon">📋</span>
            待办任务
            <span class="task-count">{{ incompleteTasks.length }}</span>
          </h2>
        </div>

        <!-- 任务卡片网格 -->
        <div class="task-grid">
          <!-- 新增任务按钮 -->
          <AddTask @task-created="loadTasks" />

          <!-- 任务卡片 -->
          <TaskCard
            v-for="task in incompleteTasks"
            :key="task.id"
            :task="task"
            @complete="handleComplete"
            @update="handleUpdate"
            @delete="handleDelete"
          />
        </div>

        <!-- 空状态 -->
        <div v-if="incompleteTasks.length === 0" class="empty-state">
          <div class="empty-icon">✨</div>
          <p class="empty-text">今天暂无任务</p>
          <p class="empty-hint">点击上方 + 按钮添加新任务</p>
        </div>
      </section>

      <!-- 已完成任务区域 -->
      <section v-if="completedTasks.length > 0" class="completed-section">
        <div class="section-header">
          <h2 class="section-title">
            <span class="title-icon">✅</span>
            已完成
            <span class="task-count completed-count">{{ completedTasks.length }}</span>
          </h2>
        </div>

        <div class="completed-list">
          <CompletedTask
            v-for="task in completedTasks"
            :key="task.id"
            :task="task"
            @delete="handleDelete"
          />
        </div>
      </section>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import TaskCard from './components/TaskCard.vue'
import AddTask from './components/AddTask.vue'
import CompletedTask from './components/CompletedTask.vue'
import YesterdayPrompt from './components/YesterdayPrompt.vue'

// ========== 状态 ==========
const tasks = ref([])
const yesterdayTasks = ref([])
const showYesterdayPrompt = ref(false)

// ========== 计算属性 ==========
const incompleteTasks = computed(() =>
  tasks.value.filter(t => !t.is_completed)
)

const completedTasks = computed(() =>
  tasks.value.filter(t => t.is_completed)
)

const currentDate = computed(() => {
  const now = new Date()
  const options = { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }
  return now.toLocaleDateString('zh-CN', options)
})

// ========== API 方法 ==========
const API_BASE = '/api'

async function loadTasks() {
  try {
    const response = await fetch(`${API_BASE}/tasks?include_completed=true`)
    if (response.ok) {
      tasks.value = await response.json()
    }
  } catch (error) {
    console.error('加载任务失败:', error)
  }
}

async function loadYesterdayTasks() {
  try {
    const response = await fetch(`${API_BASE}/tasks/yesterday`)
    if (response.ok) {
      yesterdayTasks.value = await response.json()
      if (yesterdayTasks.value.length > 0) {
        showYesterdayPrompt.value = true
      }
    }
  } catch (error) {
    console.error('加载昨日任务失败:', error)
  }
}

async function handleComplete(task) {
  try {
    const result = task.result || ''
    const response = await fetch(`${API_BASE}/tasks/${task.id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ is_completed: true, result })
    })
    if (response.ok) {
      await loadTasks()
    }
  } catch (error) {
    console.error('完成任务失败:', error)
  }
}

async function handleUpdate(task) {
  try {
    const response = await fetch(`${API_BASE}/tasks/${task.id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        is_urgent: task.is_urgent,
        is_important: task.is_important
      })
    })
    if (response.ok) {
      await loadTasks()
    }
  } catch (error) {
    console.error('更新任务失败:', error)
  }
}

async function handleDelete(taskId) {
  try {
    const response = await fetch(`${API_BASE}/tasks/${taskId}`, {
      method: 'DELETE'
    })
    if (response.ok) {
      await loadTasks()
    }
  } catch (error) {
    console.error('删除任务失败:', error)
  }
}

async function handleCarryOver(taskIds) {
  try {
    for (const taskId of taskIds) {
      await fetch(`${API_BASE}/tasks/${taskId}/carry-over`, {
        method: 'POST'
      })
    }
    showYesterdayPrompt.value = false
    await loadTasks()
  } catch (error) {
    console.error('延期任务失败:', error)
  }
}

function dismissYesterdayPrompt() {
  showYesterdayPrompt.value = false
}

// ========== 生命周期 ==========
onMounted(() => {
  loadTasks()
  loadYesterdayTasks()
})
</script>

<style scoped>
/* ====== App 容器样式 ====== */
.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

/* ====== 头部样式 ====== */
.header {
  background: var(--card-bg);
  box-shadow: var(--shadow-sm);
  padding: var(--spacing-lg) var(--spacing-xl);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.app-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: -0.02em;
}

.date-display {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  padding: var(--spacing-sm) var(--spacing-md);
  background: var(--primary-bg);
  border-radius: var(--border-radius);
  color: var(--text-secondary);
  font-size: 0.9rem;
}

.date-icon {
  font-size: 1.1rem;
}

.date-text {
  font-weight: 500;
}

/* ====== 主内容区 ====== */
.main-content {
  flex: 1;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: var(--spacing-xl);
}

/* ====== 任务区域样式 ====== */
.tasks-section,
.completed-section {
  margin-bottom: var(--spacing-xl);
}

.section-header {
  margin-bottom: var(--spacing-lg);
}

.section-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
}

.title-icon {
  font-size: 1.3rem;
}

.task-count {
  background: var(--text-primary);
  color: white;
  padding: 2px 10px;
  border-radius: 12px;
  font-size: 0.85rem;
  font-weight: 600;
}

.completed-count {
  background: var(--gray-completed);
}

/* ====== 任务网格 ====== */
.task-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: var(--spacing-lg);
}

/* ====== 已完成列表 ====== */
.completed-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: var(--spacing-md);
}

/* ====== 空状态 ====== */
.empty-state {
  text-align: center;
  padding: var(--spacing-xl) * 2;
  color: var(--text-muted);
}

.empty-icon {
  font-size: 3rem;
  margin-bottom: var(--spacing-md);
}

.empty-text {
  font-size: 1.1rem;
  font-weight: 500;
  margin-bottom: var(--spacing-xs);
}

.empty-hint {
  font-size: 0.9rem;
}

/* ====== 响应式 ====== */
@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    gap: var(--spacing-md);
    text-align: center;
  }

  .main-content {
    padding: var(--spacing-md);
  }

  .task-grid,
  .completed-list {
    grid-template-columns: 1fr;
  }
}
</style>