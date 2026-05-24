<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">🐾 宠物管理</h2>
      <el-button type="primary" icon="el-icon-plus" @click="handleAdd">新增宠物</el-button>
    </div>

    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="关键词">
          <el-input
            v-model="searchForm.search"
            placeholder="宠物名/品种"
            clearable
            @keyup.enter.native="handleSearch"
          />
        </el-form-item>
        <el-form-item label="物种">
          <el-select v-model="searchForm.species" placeholder="全部" clearable>
            <el-option label="狗" value="狗" />
            <el-option label="猫" value="猫" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
        <el-form-item label="主人">
          <el-select
            v-model="searchForm.customer_id"
            placeholder="选择主人"
            clearable
            filterable
            remote
            :remote-method="searchCustomers"
          >
            <el-option
              v-for="customer in customerList"
              :key="customer.id"
              :label="customer.name + ' - ' + customer.phone"
              :value="customer.id"
            />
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
        <el-table-column prop="id" label="ID" width="70" align="center" />
        <el-table-column prop="name" label="宠物名" width="100" />
        <el-table-column prop="customer_name" label="主人" width="100" />
        <el-table-column prop="species" label="物种" width="80" align="center">
          <template slot-scope="scope">
            <el-tag v-if="scope.row.species === '狗'" type="primary" size="small">🐕 狗</el-tag>
            <el-tag v-else-if="scope.row.species === '猫'" type="warning" size="small">🐈 猫</el-tag>
            <el-tag v-else size="small">{{ scope.row.species }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="breed" label="品种" width="120" />
        <el-table-column prop="gender" label="性别" width="80" align="center" />
        <el-table-column prop="weight" label="体重(kg)" width="100" align="center" />
        <el-table-column prop="color" label="毛色" width="100" />
        <el-table-column label="已绝育" width="80" align="center">
          <template slot-scope="scope">
            <el-tag :type="scope.row.sterilized ? 'success' : 'info'" size="small">
              {{ scope.row.sterilized ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="vaccine_status" label="疫苗状态" width="120" />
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
        ref="petForm"
        :model="petForm"
        :rules="formRules"
        label-width="100px"
      >
        <el-form-item label="主人" prop="customer_id">
          <el-select
            v-model="petForm.customer_id"
            placeholder="选择主人"
            style="width: 100%"
            filterable
            remote
            :remote-method="searchCustomers"
          >
            <el-option
              v-for="customer in customerList"
              :key="customer.id"
              :label="customer.name + ' - ' + customer.phone"
              :value="customer.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="宠物名" prop="name">
          <el-input v-model="petForm.name" placeholder="请输入宠物名" />
        </el-form-item>
        <el-form-item label="物种" prop="species">
          <el-select v-model="petForm.species" style="width: 100%">
            <el-option label="狗" value="狗" />
            <el-option label="猫" value="猫" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
        <el-form-item label="品种">
          <el-input v-model="petForm.breed" placeholder="请输入品种" />
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="petForm.gender">
            <el-radio label="公">公</el-radio>
            <el-radio label="母">母</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="生日">
          <el-date-picker
            v-model="petForm.birthday"
            type="date"
            placeholder="选择日期"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="体重(kg)">
          <el-input-number
            v-model="petForm.weight"
            :min="0"
            :precision="2"
            :step="0.1"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="毛色">
          <el-input v-model="petForm.color" placeholder="请输入毛色" />
        </el-form-item>
        <el-form-item label="已绝育">
          <el-radio-group v-model="petForm.sterilized">
            <el-radio :label="1">是</el-radio>
            <el-radio :label="0">否</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="疫苗状态">
          <el-select v-model="petForm.vaccine_status" style="width: 100%">
            <el-option label="未接种" value="未接种" />
            <el-option label="已接种" value="已接种" />
            <el-option label="已接种全部疫苗" value="已接种全部疫苗" />
            <el-option label="待接种狂犬疫苗" value="待接种狂犬疫苗" />
          </el-select>
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="petForm.remark" type="textarea" :rows="2" placeholder="请输入备注" />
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
import { petApi, customerApi } from '@/api'

export default {
  name: 'Pets',
  data() {
    return {
      loading: false,
      submitting: false,
      dialogVisible: false,
      isEdit: false,
      currentId: null,
      tableData: [],
      customerList: [],
      searchForm: {
        search: '',
        species: '',
        customer_id: ''
      },
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      petForm: {
        customer_id: '',
        name: '',
        species: '狗',
        breed: '',
        gender: '公',
        birthday: '',
        weight: null,
        color: '',
        sterilized: 0,
        vaccine_status: '',
        remark: ''
      },
      formRules: {
        customer_id: [{ required: true, message: '请选择主人', trigger: 'change' }],
        name: [{ required: true, message: '请输入宠物名', trigger: 'blur' }],
        species: [{ required: true, message: '请选择物种', trigger: 'change' }]
      }
    }
  },
  computed: {
    dialogTitle() {
      return this.isEdit ? '编辑宠物' : '新增宠物'
    }
  },
  mounted() {
    this.loadData()
    this.loadCustomers()
  },
  methods: {
    loadData() {
      this.loading = true
      const params = {
        page: this.pagination.page,
        page_size: this.pagination.page_size,
        ...this.searchForm
      }
      petApi.getList(params)
        .then(response => {
          this.tableData = response.items
          this.pagination.total = response.total
        })
        .catch(() => {})
        .finally(() => {
          this.loading = false
        })
    },
    loadCustomers() {
      customerApi.getAll().then(response => {
        this.customerList = response
      }).catch(() => {})
    },
    searchCustomers(query) {
      if (query) {
        customerApi.getAll({ search: query }).then(response => {
          this.customerList = response
        }).catch(() => {})
      } else {
        this.loadCustomers()
      }
    },
    handleSearch() {
      this.pagination.page = 1
      this.loadData()
    },
    handleReset() {
      this.searchForm = { search: '', species: '', customer_id: '' }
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
      this.petForm = { ...row }
      this.dialogVisible = true
    },
    handleView(row) {
      this.$message.info('查看宠物：' + row.name)
    },
    handleDelete(row) {
      this.$confirm(`确定要删除宠物"${row.name}"吗？`, '提示', {
        type: 'warning'
      }).then(() => {
        petApi.delete(row.id).then(() => {
          this.$message.success('删除成功')
          this.loadData()
        }).catch(() => {})
      }).catch(() => {})
    },
    handleSubmit() {
      this.$refs.petForm.validate(valid => {
        if (valid) {
          this.submitting = true
          const request = this.isEdit
            ? petApi.update(this.currentId, this.petForm)
            : petApi.create(this.petForm)
          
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
      this.petForm = {
        customer_id: '',
        name: '',
        species: '狗',
        breed: '',
        gender: '公',
        birthday: '',
        weight: null,
        color: '',
        sterilized: 0,
        vaccine_status: '',
        remark: ''
      }
      this.$refs.petForm && this.$refs.petForm.resetFields()
    },
    formatDate(date) {
      return this.$dayjs(date).format('YYYY-MM-DD HH:mm:ss')
    }
  }
}
</script>
