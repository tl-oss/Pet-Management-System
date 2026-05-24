<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">📊 仪表板</h2>
      <span class="subtitle">欢迎回来，{{ userName }}！今天是 {{ today }}</span>
    </div>

    <div class="card-container">
      <div class="stat-card" style="border-left: 4px solid #409eff;">
        <div class="stat-label">👥 客户总数</div>
        <div class="stat-value">{{ stats.total_customers }}</div>
      </div>
      <div class="stat-card" style="border-left: 4px solid #67c23a;">
        <div class="stat-label">🐾 宠物总数</div>
        <div class="stat-value">{{ stats.total_pets }}</div>
      </div>
      <div class="stat-card" style="border-left: 4px solid #e6a23c;">
        <div class="stat-label">📋 今日订单</div>
        <div class="stat-value">{{ stats.today_orders }}</div>
      </div>
      <div class="stat-card" style="border-left: 4px solid #f56c6c;">
        <div class="stat-label">💰 今日营收</div>
        <div class="stat-value">¥{{ stats.today_revenue }}</div>
      </div>
      <div class="stat-card" style="border-left: 4px solid #909399;">
        <div class="stat-label">⏳ 待处理订单</div>
        <div class="stat-value">{{ stats.pending_orders }}</div>
      </div>
      <div class="stat-card" style="border-left: 4px solid #8e44ad;">
        <div class="stat-label">🛠️ 服务项目</div>
        <div class="stat-value">{{ stats.total_services }}</div>
      </div>
    </div>

    <div class="dashboard-grid">
      <div class="dashboard-panel">
        <h3 class="panel-title">快捷操作</h3>
        <div class="quick-actions">
          <el-button type="primary" size="large" icon="el-icon-plus" @click="$router.push('/customers')">
            新增客户
          </el-button>
          <el-button type="success" size="large" icon="el-icon-goods" @click="$router.push('/pets')">
            新增宠物
          </el-button>
          <el-button type="warning" size="large" icon="el-icon-s-order" @click="$router.push('/orders')">
            新增订单
          </el-button>
          <el-button type="info" size="large" icon="el-icon-document" @click="$router.push('/medical-records')">
            医疗记录
          </el-button>
        </div>
      </div>

      <div class="dashboard-panel">
        <h3 class="panel-title">系统信息</h3>
        <div class="system-info">
          <p><strong>系统版本:</strong> v1.0.0</p>
          <p><strong>运行环境:</strong> FastAPI + Vue 2</p>
          <p><strong>数据库:</strong> MySQL 8+</p>
          <p><strong>当前用户:</strong> {{ userName }}</p>
          <p><strong>用户角色:</strong> {{ userRole === 'admin' ? '管理员' : '普通员工' }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { dashboardApi } from '@/api'

export default {
  name: 'Dashboard',
  data() {
    return {
      stats: {
        total_customers: 0,
        total_pets: 0,
        today_orders: 0,
        today_revenue: '0.00',
        pending_orders: 0,
        total_services: 0
      }
    }
  },
  computed: {
    userName() {
      return this.$store.getters.userName
    },
    userRole() {
      return this.$store.getters.userRole
    },
    today() {
      return this.$dayjs().format('YYYY年MM月DD日')
    }
  },
  mounted() {
    this.loadStats()
  },
  methods: {
    loadStats() {
      dashboardApi.getStats().then(response => {
        this.stats = response
      }).catch(() => {})
    }
  }
}
</script>

<style lang="scss" scoped>
.dashboard-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
}

.dashboard-panel {
  background: #fff;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.panel-title {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 20px;
  color: #303133;
  padding-bottom: 10px;
  border-bottom: 1px solid #ebeef5;
}

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;

  .el-button {
    flex: 1;
    min-width: 150px;
    padding: 20px;
    font-size: 15px;
  }
}

.system-info {
  p {
    margin-bottom: 12px;
    color: #606266;
    line-height: 1.6;

    strong {
      color: #303133;
      min-width: 80px;
      display: inline-block;
    }
  }
}

.subtitle {
  color: #909399;
  font-size: 14px;
}

@media (max-width: 1200px) {
  .dashboard-grid {
    grid-template-columns: 1fr;
  }
}
</style>
