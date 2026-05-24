<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">👥 客户管理</h2>
      <el-button type="primary" icon="el-icon-plus" @click="handleAdd">新增客户</el-button>
    </div>

    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="关键词">
          <el-input
            v-model="searchForm.search"
            placeholder="姓名/手机号"
            clearable
            @keyup.enter.native="handleSearch"
          />
        </el-form-item>
        <el-form-item label="会员等级">
          <el-select v-model="searchForm.member_level" placeholder="全部" clearable>
            <el-option label="普通" value="普通" />
            <el-option label="普通会员" value="普通会员" />
            <el-option label="黄金会员" value="黄金会员" />
            <el-option label="VIP会员" value="VIP会员" />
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
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="gender" label="性别" width="80" align="center">
          <template slot-scope="scope">
            <span :class="scope.row.gender === '男' ? 'text-blue' : 'text-pink'">
              {{ scope.row.gender || '-' }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="member_level" label="会员等级" width="100" align="center">
          <template slot-scope="scope">
            <el-tag :type="getLevelTagType(scope.row.member_level)" size="small">
              {{ scope.row.member_level }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="points" label="积分" width="100" align="center" />
        <el-table-column prop="balance" label="余额" width="100" align="center">
          <template slot-scope="scope">¥{{ scope.row.balance }}</template>
        </el-table-column>
        <el-table-column prop="address" label="地址" show-overflow-tooltip />
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template slot-scope="scope">
            {{ formatDate(scope.row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" align="center" fixed="right">
          <template slot-scope="scope">
            <el-button type="text" size="small" @click="handleView(scope.row)">查看</el-button>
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
      width="600px"
      @close="handleDialogClose"
    >
      <el-form
        ref="customerForm"
        :model="customerForm"
        :rules="formRules"
        label-width="100px"
      >
        <el-form-item label="姓名" prop="name">
          <el-input v-model="customerForm.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="手机号" prop="phone">
          <el-input v-model="customerForm.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="customerForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="生日">
          <el-date-picker
            v-model="customerForm.birthday"
            type="date"
            placeholder="选择日期"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="会员等级" prop="member_level">
          <el-select v-model="customerForm.member_level" style="width: 100%">
            <el-option label="普通" value="普通" />
            <el-option label="普通会员" value="普通会员" />
            <el-option label="黄金会员" value="黄金会员" />
            <el-option label="VIP会员" value="VIP会员" />
          </el-select>
        </el-form-item>
        <el-form-item label="积分">
          <el-input-number v-model="customerForm.points" :min="0" style="width: 100%" />
        </el-form-item>
        <el-form-item label="余额">
          <el-input-number
            v-model="customerForm.balance"
            :min="0"
            :precision="2"
            :step="10"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="地址">
          <el-input v-model="customerForm.address" type="textarea" :rows="2" placeholder="请输入地址" />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="customerForm.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="customerForm.remark" type="textarea" :rows="2" placeholder="请输入备注" />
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
import { customerApi } from '@/api'

export default {
  name: 'Customers',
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
        member_level: ''
      },
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      customerForm: {
        name: '',
        phone: '',
        gender: '',
        birthday: '',
        member_level: '普通',
        points: 0,
        balance: 0,
        address: '',
        email: '',
        remark: ''
      },
      formRules: {
        name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
        phone: [{ required: true, message: '请输入手机号', trigger: 'blur' }],
        member_level: [{ required: true, message: '请选择会员等级', trigger: 'change' }]
      }
    }
  },
  computed: {
    dialogTitle() {
      return this.isEdit ? '编辑客户' : '新增客户'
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
      customerApi.getList(params)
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
      this.searchForm = { search: '', member_level: '' }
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
      this.customerForm = { ...row }
      this.dialogVisible = true
    },
    handleView(row) {
      this.$message.info('查看功能：' + row.name)
    },
    handleDelete(row) {
      this.$confirm(`确定要删除客户"${row.name}"吗？`, '提示', {
        type: 'warning'
      }).then(() => {
        customerApi.delete(row.id).then(() => {
          this.$message.success('删除成功')
          this.loadData()
        }).catch(() => {})
      }).catch(() => {})
    },
    handleSubmit() {
      this.$refs.customerForm.validate(valid => {
        if (valid) {
          this.submitting = true
          const request = this.isEdit
            ? customerApi.update(this.currentId, this.customerForm)
            : customerApi.create(this.customerForm)
          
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
      this.customerForm = {
        name: '',
        phone: '',
        gender: '',
        birthday: '',
        member_level: '普通',
        points: 0,
        balance: 0,
        address: '',
        email: '',
        remark: ''
      }
      this.$refs.customerForm && this.$refs.customerForm.resetFields()
    },
    getLevelTagType(level) {
      const types = {
        '普通': 'info',
        '普通会员': '',
        '黄金会员': 'warning',
        'VIP会员': 'success'
      }
      return types[level] || ''
    },
    formatDate(date) {
      return this.$dayjs(date).format('YYYY-MM-DD HH:mm:ss')
    }
  }
}
</script>

<style lang="scss" scoped>
.text-blue {
  color: #409eff;
}
.text-pink {
  color: #f56c6c;
}
</style>
