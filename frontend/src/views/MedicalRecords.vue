<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">📋 医疗记录</h2>
      <el-button type="primary" icon="el-icon-plus" @click="handleAdd">新增记录</el-button>
    </div>

    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="关键词">
          <el-input
            v-model="searchForm.search"
            placeholder="症状/诊断/医生"
            clearable
            @keyup.enter.native="handleSearch"
          />
        </el-form-item>
        <el-form-item label="就诊类型">
          <el-select v-model="searchForm.visit_type" placeholder="全部" clearable>
            <el-option label="常规体检" value="常规体检" />
            <el-option label="疫苗接种" value="疫苗接种" />
            <el-option label="疾病诊疗" value="疾病诊疗" />
            <el-option label="体检" value="体检" />
            <el-option label="手术" value="手术" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期范围">
          <el-date-picker
            v-model="dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            value-format="yyyy-MM-dd"
          />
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
        <el-table-column prop="pet_name" label="宠物" width="100" />
        <el-table-column prop="customer_name" label="主人" width="100" />
        <el-table-column prop="visit_date" label="就诊日期" width="120" />
        <el-table-column prop="visit_type" label="就诊类型" width="100" align="center">
          <template slot-scope="scope">
            <el-tag size="small">{{ scope.row.visit_type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="symptoms" label="症状" show-overflow-tooltip />
        <el-table-column prop="diagnosis" label="诊断" show-overflow-tooltip />
        <el-table-column prop="doctor" label="医生" width="100" />
        <el-table-column prop="cost" label="费用(元)" width="100" align="center">
          <template slot-scope="scope">¥{{ scope.row.cost }}</template>
        </el-table-column>
        <el-table-column prop="next_visit" label="下次复诊" width="120">
          <template slot-scope="scope">
            <span v-if="scope.row.next_visit" :class="isOverdue(scope.row.next_visit) ? 'text-red' : ''">
              {{ scope.row.next_visit }}
            </span>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" align="center" fixed="right">
          <template slot-scope="scope">
            <el-button type="text" size="small" @click="handleView(scope.row)">详情</el-button>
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
      width="700px"
      @close="handleDialogClose"
    >
      <el-form
        ref="recordForm"
        :model="recordForm"
        :rules="formRules"
        label-width="100px"
      >
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="宠物" prop="pet_id">
              <el-select
                v-model="recordForm.pet_id"
                placeholder="选择宠物"
                style="width: 100%"
                filterable
                @change="handlePetChange"
              >
                <el-option
                  v-for="pet in petList"
                  :key="pet.id"
                  :label="pet.name + ' (' + pet.species + ')'"
                  :value="pet.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="主人" prop="customer_id">
              <el-select
                v-model="recordForm.customer_id"
                placeholder="选择主人"
                style="width: 100%"
                filterable
              >
                <el-option
                  v-for="customer in customerList"
                  :key="customer.id"
                  :label="customer.name + ' - ' + customer.phone"
                  :value="customer.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="就诊日期" prop="visit_date">
              <el-date-picker
                v-model="recordForm.visit_date"
                type="date"
                placeholder="选择日期"
                style="width: 100%"
                value-format="yyyy-MM-dd"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="就诊类型" prop="visit_type">
              <el-select v-model="recordForm.visit_type" style="width: 100%">
                <el-option label="常规体检" value="常规体检" />
                <el-option label="疫苗接种" value="疫苗接种" />
                <el-option label="疾病诊疗" value="疾病诊疗" />
                <el-option label="体检" value="体检" />
                <el-option label="手术" value="手术" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="症状">
          <el-input
            v-model="recordForm.symptoms"
            type="textarea"
            :rows="2"
            placeholder="请输入症状"
          />
        </el-form-item>
        <el-form-item label="诊断">
          <el-input
            v-model="recordForm.diagnosis"
            type="textarea"
            :rows="2"
            placeholder="请输入诊断结果"
          />
        </el-form-item>
        <el-form-item label="治疗方案">
          <el-input
            v-model="recordForm.treatment"
            type="textarea"
            :rows="2"
            placeholder="请输入治疗方案"
          />
        </el-form-item>
        <el-form-item label="处方">
          <el-input
            v-model="recordForm.prescription"
            type="textarea"
            :rows="2"
            placeholder="请输入处方"
          />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="医生">
              <el-input v-model="recordForm.doctor" placeholder="请输入医生姓名" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="费用(元)">
              <el-input-number
                v-model="recordForm.cost"
                :min="0"
                :precision="2"
                :step="10"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="下次复诊">
          <el-date-picker
            v-model="recordForm.next_visit"
            type="date"
            placeholder="选择日期（可选）"
            style="width: 100%"
            value-format="yyyy-MM-dd"
          />
        </el-form-item>
        <el-form-item label="备注">
          <el-input
            v-model="recordForm.remark"
            type="textarea"
            :rows="2"
            placeholder="请输入备注"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitting">确定</el-button>
      </div>
    </el-dialog>

    <el-dialog title="医疗记录详情" :visible.sync="detailVisible" width="600px">
      <div v-if="currentDetail" class="detail-content">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="宠物">{{ currentDetail.pet_name }}</el-descriptions-item>
          <el-descriptions-item label="主人">{{ currentDetail.customer_name }}</el-descriptions-item>
          <el-descriptions-item label="就诊日期">{{ currentDetail.visit_date }}</el-descriptions-item>
          <el-descriptions-item label="就诊类型">{{ currentDetail.visit_type }}</el-descriptions-item>
          <el-descriptions-item label="医生">{{ currentDetail.doctor || '-' }}</el-descriptions-item>
          <el-descriptions-item label="费用">¥{{ currentDetail.cost }}</el-descriptions-item>
          <el-descriptions-item label="症状" :span="2">{{ currentDetail.symptoms || '-' }}</el-descriptions-item>
          <el-descriptions-item label="诊断" :span="2">{{ currentDetail.diagnosis || '-' }}</el-descriptions-item>
          <el-descriptions-item label="治疗方案" :span="2">{{ currentDetail.treatment || '-' }}</el-descriptions-item>
          <el-descriptions-item label="处方" :span="2">{{ currentDetail.prescription || '-' }}</el-descriptions-item>
          <el-descriptions-item label="下次复诊">{{ currentDetail.next_visit || '-' }}</el-descriptions-item>
          <el-descriptions-item label="创建时间">{{ formatDate(currentDetail.created_at) }}</el-descriptions-item>
          <el-descriptions-item label="备注" :span="2">{{ currentDetail.remark || '-' }}</el-descriptions-item>
        </el-descriptions>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { medicalRecordApi, petApi, customerApi } from '@/api'

export default {
  name: 'MedicalRecords',
  data() {
    return {
      loading: false,
      submitting: false,
      dialogVisible: false,
      detailVisible: false,
      isEdit: false,
      currentId: null,
      currentDetail: null,
      tableData: [],
      petList: [],
      customerList: [],
      dateRange: [],
      searchForm: {
        search: '',
        visit_type: '',
        pet_id: '',
        customer_id: ''
      },
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      recordForm: {
        pet_id: '',
        customer_id: '',
        visit_date: '',
        visit_type: '常规体检',
        symptoms: '',
        diagnosis: '',
        treatment: '',
        prescription: '',
        doctor: '',
        cost: 0,
        next_visit: '',
        remark: ''
      },
      formRules: {
        pet_id: [{ required: true, message: '请选择宠物', trigger: 'change' }],
        customer_id: [{ required: true, message: '请选择主人', trigger: 'change' }],
        visit_date: [{ required: true, message: '请选择就诊日期', trigger: 'change' }],
        visit_type: [{ required: true, message: '请选择就诊类型', trigger: 'change' }]
      }
    }
  },
  computed: {
    dialogTitle() {
      return this.isEdit ? '编辑记录' : '新增记录'
    }
  },
  mounted() {
    this.loadData()
    this.loadPets()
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
      if (this.dateRange && this.dateRange.length === 2) {
        params.start_date = this.dateRange[0]
        params.end_date = this.dateRange[1]
      }
      medicalRecordApi.getList(params)
        .then(response => {
          this.tableData = response.items
          this.pagination.total = response.total
        })
        .catch(() => {})
        .finally(() => {
          this.loading = false
        })
    },
    loadPets() {
      petApi.getAll().then(response => {
        this.petList = response
      }).catch(() => {})
    },
    loadCustomers() {
      customerApi.getAll().then(response => {
        this.customerList = response
      }).catch(() => {})
    },
    handlePetChange(petId) {
      const pet = this.petList.find(p => p.id === petId)
      if (pet) {
        this.recordForm.customer_id = pet.customer_id
      }
    },
    handleSearch() {
      this.pagination.page = 1
      this.loadData()
    },
    handleReset() {
      this.searchForm = { search: '', visit_type: '', pet_id: '', customer_id: '' }
      this.dateRange = []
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
      this.recordForm = { ...row }
      this.dialogVisible = true
    },
    handleView(row) {
      this.currentDetail = row
      this.detailVisible = true
    },
    handleDelete(row) {
      this.$confirm('确定要删除这条医疗记录吗？', '提示', {
        type: 'warning'
      }).then(() => {
        medicalRecordApi.delete(row.id).then(() => {
          this.$message.success('删除成功')
          this.loadData()
        }).catch(() => {})
      }).catch(() => {})
    },
    handleSubmit() {
      this.$refs.recordForm.validate(valid => {
        if (valid) {
          this.submitting = true
          const request = this.isEdit
            ? medicalRecordApi.update(this.currentId, this.recordForm)
            : medicalRecordApi.create(this.recordForm)
          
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
      this.recordForm = {
        pet_id: '',
        customer_id: '',
        visit_date: '',
        visit_type: '常规体检',
        symptoms: '',
        diagnosis: '',
        treatment: '',
        prescription: '',
        doctor: '',
        cost: 0,
        next_visit: '',
        remark: ''
      }
      this.$refs.recordForm && this.$refs.recordForm.resetFields()
    },
    isOverdue(date) {
      return this.$dayjs(date).isBefore(this.$dayjs(), 'day')
    },
    formatDate(date) {
      return this.$dayjs(date).format('YYYY-MM-DD HH:mm:ss')
    }
  }
}
</script>

<style lang="scss" scoped>
.text-red {
  color: #f56c6c;
  font-weight: bold;
}
.detail-content {
  padding: 10px;
}
</style>
