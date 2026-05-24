<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">🛠️ 服务项目</h2>
      <el-button type="primary" icon="el-icon-plus" @click="handleAdd">新增服务</el-button>
    </div>

    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="服务名称">
          <el-input
            v-model="searchForm.search"
            placeholder="请输入服务名称"
            clearable
            @keyup.enter.native="handleSearch"
          />
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="searchForm.category" placeholder="全部" clearable>
            <el-option label="美容护理" value="美容护理" />
            <el-option label="医疗服务" value="医疗服务" />
            <el-option label="寄养服务" value="寄养服务" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="全部" clearable>
            <el-option label="启用" :value="1" />
            <el-option label="禁用" :value="0" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" icon="el-icon-search" @click="handleSearch">搜索</el-button>
          <el-button icon="el-icon-refresh" @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="table-container">
      <el-table :data="tableData" border stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" align="center" />
        <el-table-column prop="name" label="服务名称" min-width="150" />
        <el-table-column prop="category" label="分类" width="120" align="center">
          <template slot-scope="scope">
            <el-tag :type="getCategoryTagType(scope.row.category)" size="small">
              {{ scope.row.category }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="price" label="价格(元)" width="120" align="center">
          <template slot-scope="scope">
            <span style="color: #f56c6c; font-weight: bold;">¥{{ scope.row.price }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="duration" label="时长(分钟)" width="120" align="center">
          <template slot-scope="scope">
            {{ scope.row.duration ? scope.row.duration + '分钟' : '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" show-overflow-tooltip />
        <el-table-column label="状态" width="100" align="center">
          <template slot-scope="scope">
            <el-tag :type="scope.row.status === 1 ? 'success' : 'info'" size="small">
              {{ scope.row.status === 1 ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template slot-scope="scope">
            {{ formatDate(scope.row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" align="center" fixed="right">
          <template slot-scope="scope">
            <el-button type="text" size="small" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button type="text" size="small" style="color: #f56c6c" @click="handleDelete(scope.row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-container">
        <el-pagination
          :current-page="pagination.page"
          :page-size="pagination.page_size"
          :total="pagination.total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
        />
      </div>
    </div>

    <el-dialog
      :title="dialogTitle"
      :visible.sync="dialogVisible"
      width="500px"
      @close="handleDialogClose"
    >
      <el-form
        ref="serviceForm"
        :model="serviceForm"
        :rules="formRules"
        label-width="100px"
      >
        <el-form-item label="服务名称" prop="name">
          <el-input v-model="serviceForm.name" placeholder="请输入服务名称" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="serviceForm.category" style="width: 100%">
            <el-option label="美容护理" value="美容护理" />
            <el-option label="医疗服务" value="医疗服务" />
            <el-option label="寄养服务" value="寄养服务" />
          </el-select>
        </el-form-item>
        <el-form-item label="价格(元)" prop="price">
          <el-input-number
            v-model="serviceForm.price"
            :min="0"
            :precision="2"
            :step="10"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="时长(分钟)">
          <el-input-number
            v-model="serviceForm.duration"
            :min="0"
            :step="10"
            placeholder="可选"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="serviceForm.status">
            <el-radio :label="1">启用</el-radio>
            <el-radio :label="0">禁用</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="描述">
          <el-input
            v-model="serviceForm.description"
            type="textarea"
            :rows="3"
            placeholder="请输入服务描述"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitting">确定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { serviceApi } from '@/api'

export default {
  name: 'Services',
  data() {
    return {
      loading: false,
      submitting: false,
      dialogVisible: false,
      isEdit: false,
      currentId: null,
      tableData: [],
      searchForm: {
        search: '',
        category: '',
        status: ''
      },
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      serviceForm: {
        name: '',
        category: '美容护理',
        price: 0,
        duration: null,
        description: '',
        status: 1
      },
      formRules: {
        name: [{ required: true, message: '请输入服务名称', trigger: 'blur' }],
        category: [{ required: true, message: '请选择分类', trigger: 'change' }],
        price: [{ required: true, message: '请输入价格', trigger: 'blur' }],
        status: [{ required: true, message: '请选择状态', trigger: 'change' }]
      }
    }
  },
  computed: {
    dialogTitle() {
      return this.isEdit ? '编辑服务' : '新增服务'
    }
  },
  mounted() {
    this.loadData()
  },
  methods: {
    loadData() {
      this.loading = true
      const params = {
        page: this.pagination.page,
        page_size: this.pagination.page_size,
        ...this.searchForm
      }
      serviceApi.getList(params)
        .then(response => {
          this.tableData = response.items
          this.pagination.total = response.total
        })
        .catch(() => {})
        .finally(() => {
          this.loading = false
        })
    },
    handleSearch() {
      this.pagination.page = 1
      this.loadData()
    },
    handleReset() {
      this.searchForm = { search: '', category: '', status: '' }
      this.handleSearch()
    },
    handlePageChange(page) {
      this.pagination.page = page
      this.loadData()
    },
    handleSizeChange(size) {
      this.pagination.page_size = size
      this.pagination.page = 1
      this.loadData()
    },
    handleAdd() {
      this.isEdit = false
      this.currentId = null
      this.resetForm()
      this.dialogVisible = true
    },
    handleEdit(row) {
      this.isEdit = true
      this.currentId = row.id
      this.serviceForm = { ...row }
      this.dialogVisible = true
    },
    handleDelete(row) {
      this.$confirm(`确定要删除服务"${row.name}"吗？`, '提示', {
        type: 'warning'
      }).then(() => {
        serviceApi.delete(row.id).then(() => {
          this.$message.success('删除成功')
          this.loadData()
        }).catch(() => {})
      }).catch(() => {})
    },
    handleSubmit() {
      this.$refs.serviceForm.validate(valid => {
        if (valid) {
          this.submitting = true
          const request = this.isEdit
            ? serviceApi.update(this.currentId, this.serviceForm)
            : serviceApi.create(this.serviceForm)
          
          request
            .then(() => {
              this.$message.success(this.isEdit ? '更新成功' : '创建成功')
              this.dialogVisible = false
              this.loadData()
            })
            .catch(() => {})
            .finally(() => {
              this.submitting = false
            })
        }
      })
    },
    handleDialogClose() {
      this.resetForm()
    },
    resetForm() {
      this.serviceForm = {
        name: '',
        category: '美容护理',
        price: 0,
        duration: null,
        description: '',
        status: 1
      }
      this.$refs.serviceForm && this.$refs.serviceForm.resetFields()
    },
    getCategoryTagType(category) {
      const types = {
        '美容护理': 'warning',
        '医疗服务': 'danger',
        '寄养服务': 'success'
      }
      return types[category] || 'info'
    },
    formatDate(date) {
      return this.$dayjs(date).format('YYYY-MM-DD HH:mm:ss')
    }
  }
}
</script>
