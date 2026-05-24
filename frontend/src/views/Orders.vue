<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">📋 订单管理</h2>
      <el-button type="primary" icon="el-icon-plus" @click="handleAdd">新增订单</el-button>
    </div>

    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="订单号">
          <el-input
            v-model="searchForm.search"
            placeholder="请输入订单号"
            clearable
            @keyup.enter.native="handleSearch"
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="全部" clearable>
            <el-option label="待支付" value="待支付" />
            <el-option label="进行中" value="进行中" />
            <el-option label="已完成" value="已完成" />
            <el-option label="已取消" value="已取消" />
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
        <el-table-column prop="order_no" label="订单号" width="180" />
        <el-table-column prop="customer_name" label="客户" width="100" />
        <el-table-column prop="pet_name" label="宠物" width="100" />
        <el-table-column prop="total_amount" label="总金额" width="100" align="center">
          <template slot-scope="scope">¥{{ scope.row.total_amount }}</template>
        </el-table-column>
        <el-table-column prop="discount" label="优惠" width="100" align="center">
          <template slot-scope="scope">¥{{ scope.row.discount }}</template>
        </el-table-column>
        <el-table-column prop="actual_amount" label="实付金额" width="100" align="center">
          <template slot-scope="scope">
            <span style="color: #f56c6c; font-weight: bold;">¥{{ scope.row.actual_amount }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="paid_amount" label="已付金额" width="100" align="center">
          <template slot-scope="scope">¥{{ scope.row.paid_amount }}</template>
        </el-table-column>
        <el-table-column label="状态" width="100" align="center">
          <template slot-scope="scope">
            <el-tag :type="getStatusTagType(scope.row.status)" size="small">
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="payment_method" label="支付方式" width="100" align="center" />
        <el-table-column prop="employee_name" label="操作人" width="100" />
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template slot-scope="scope">
            {{ formatDate(scope.row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="220" align="center" fixed="right">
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
      width="800px"
      @close="handleDialogClose"
    >
      <el-form
        ref="orderForm"
        :model="orderForm"
        :rules="formRules"
        label-width="100px"
      >
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="客户">
              <el-select
                v-model="orderForm.customer_id"
                placeholder="选择客户"
                style="width: 100%"
                filterable
                clearable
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
          <el-col :span="12">
            <el-form-item label="宠物">
              <el-select
                v-model="orderForm.pet_id"
                placeholder="选择宠物"
                style="width: 100%"
                filterable
                clearable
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
        </el-row>

        <el-divider content-position="left">服务项目</el-divider>
        
        <el-table :data="orderForm.items" border size="small">
          <el-table-column label="服务项目" min-width="150">
            <template slot-scope="scope">
              <el-select
                v-model="scope.row.service_id"
                placeholder="选择服务"
                style="width: 100%"
                filterable
                @change="(val) => handleServiceChange(val, scope.$index)"
              >
                <el-option
                  v-for="service in serviceList"
                  :key="service.id"
                  :label="service.name"
                  :value="service.id"
                />
              </el-select>
            </template>
          </el-table-column>
          <el-table-column label="单价" width="120">
            <template slot-scope="scope">
              <el-input-number
                v-model="scope.row.unit_price"
                :min="0"
                :precision="2"
                :step="10"
                style="width: 100%"
                @change="calculateSubtotal(scope.$index)"
              />
            </template>
          </el-table-column>
          <el-table-column label="数量" width="100">
            <template slot-scope="scope">
              <el-input-number
                v-model="scope.row.quantity"
                :min="1"
                style="width: 100%"
                @change="calculateSubtotal(scope.$index)"
              />
            </template>
          </el-table-column>
          <el-table-column label="小计" width="120">
            <template slot-scope="scope">¥{{ scope.row.subtotal }}</template>
          </el-table-column>
          <el-table-column label="操作" width="80" align="center">
            <template slot-scope="scope">
              <el-button type="danger" icon="el-icon-delete" size="small" @click="removeItem(scope.$index)"></el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <div style="margin: 10px 0;">
          <el-button type="success" icon="el-icon-plus" size="small" @click="addItem">添加服务</el-button>
        </div>

        <el-divider content-position="left">费用信息</el-divider>

        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="总金额">
              <el-input-number
                v-model="orderForm.total_amount"
                :min="0"
                :precision="2"
                style="width: 100%"
                readonly
              />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="优惠金额">
              <el-input-number
                v-model="orderForm.discount"
                :min="0"
                :precision="2"
                style="width: 100%"
                @change="calculateActual"
              />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="实付金额">
              <el-input-number
                v-model="orderForm.actual_amount"
                :min="0"
                :precision="2"
                style="width: 100%"
                readonly
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="已付金额">
              <el-input-number
                v-model="orderForm.paid_amount"
                :min="0"
                :precision="2"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="支付方式">
              <el-select v-model="orderForm.payment_method" style="width: 100%" clearable>
                <el-option label="微信支付" value="微信支付" />
                <el-option label="支付宝" value="支付宝" />
                <el-option label="现金" value="现金" />
                <el-option label="银行卡" value="银行卡" />
                <el-option label="会员余额" value="会员余额" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="订单状态" prop="status">
              <el-select v-model="orderForm.status" style="width: 100%">
                <el-option label="待支付" value="待支付" />
                <el-option label="进行中" value="进行中" />
                <el-option label="已完成" value="已完成" />
                <el-option label="已取消" value="已取消" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="备注">
          <el-input
            v-model="orderForm.remark"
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

    <el-dialog title="订单详情" :visible.sync="detailVisible" width="700px">
      <div v-if="currentDetail" class="detail-content">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="订单号">{{ currentDetail.order_no }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="getStatusTagType(currentDetail.status)" size="small">
              {{ currentDetail.status }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="客户">{{ currentDetail.customer_name || '-' }}</el-descriptions-item>
          <el-descriptions-item label="宠物">{{ currentDetail.pet_name || '-' }}</el-descriptions-item>
          <el-descriptions-item label="总金额">¥{{ currentDetail.total_amount }}</el-descriptions-item>
          <el-descriptions-item label="优惠">¥{{ currentDetail.discount }}</el-descriptions-item>
          <el-descriptions-item label="实付金额">¥{{ currentDetail.actual_amount }}</el-descriptions-item>
          <el-descriptions-item label="已付金额">¥{{ currentDetail.paid_amount }}</el-descriptions-item>
          <el-descriptions-item label="支付方式">{{ currentDetail.payment_method || '-' }}</el-descriptions-item>
          <el-descriptions-item label="操作人">{{ currentDetail.employee_name || '-' }}</el-descriptions-item>
          <el-descriptions-item label="创建时间">{{ formatDate(currentDetail.created_at) }}</el-descriptions-item>
          <el-descriptions-item label="更新时间">{{ formatDate(currentDetail.updated_at) }}</el-descriptions-item>
          <el-descriptions-item label="备注" :span="2">{{ currentDetail.remark || '-' }}</el-descriptions-item>
        </el-descriptions>

        <h4 style="margin: 20px 0 10px 0;">服务项目</h4>
        <el-table :data="currentDetail.items" border size="small">
          <el-table-column prop="service_name" label="服务项目" />
          <el-table-column prop="quantity" label="数量" width="80" align="center" />
          <el-table-column prop="unit_price" label="单价" width="100" align="center">
            <template slot-scope="scope">¥{{ scope.row.unit_price }}</template>
          </el-table-column>
          <el-table-column prop="subtotal" label="小计" width="100" align="center">
            <template slot-scope="scope">¥{{ scope.row.subtotal }}</template>
          </el-table-column>
        </el-table>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { orderApi, customerApi, petApi, serviceApi } from '@/api'

export default {
  name: 'Orders',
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
      customerList: [],
      petList: [],
      serviceList: [],
      dateRange: [],
      searchForm: {
        search: '',
        status: '',
        customer_id: ''
      },
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      orderForm: {
        customer_id: '',
        pet_id: '',
        total_amount: 0,
        discount: 0,
        actual_amount: 0,
        paid_amount: 0,
        payment_method: '',
        status: '待支付',
        remark: '',
        items: []
      },
      formRules: {
        status: [{ required: true, message: '请选择订单状态', trigger: 'change' }]
      }
    }
  },
  computed: {
    dialogTitle() {
      return this.isEdit ? '编辑订单' : '新增订单'
    }
  },
  mounted() {
    this.loadData()
    this.loadCustomers()
    this.loadPets()
    this.loadServices()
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
      orderApi.getList(params)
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
    loadPets() {
      petApi.getAll().then(response => {
        this.petList = response
      }).catch(() => {})
    },
    loadServices() {
      serviceApi.getAll().then(response => {
        this.serviceList = response
      }).catch(() => {})
    },
    handleSearch() {
      this.pagination.page = 1
      this.loadData()
    },
    handleReset() {
      this.searchForm = { search: '', status: '', customer_id: '' }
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
      this.orderForm = { ...row, items: row.items.map(item => ({ ...item })) }
      this.dialogVisible = true
    },
    handleView(row) {
      this.currentDetail = row
      this.detailVisible = true
    },
    handleDelete(row) {
      this.$confirm(`确定要删除订单"${row.order_no}"吗？`, '提示', {
        type: 'warning'
      }).then(() => {
        orderApi.delete(row.id).then(() => {
          this.$message.success('删除成功')
          this.loadData()
        }).catch(() => {})
      }).catch(() => {})
    },
    addItem() {
      this.orderForm.items.push({
        service_id: '',
        service_name: '',
        quantity: 1,
        unit_price: 0,
        subtotal: 0,
        remark: ''
      })
    },
    removeItem(index) {
      this.orderForm.items.splice(index, 1)
      this.calculateTotal()
    },
    handleServiceChange(serviceId, index) {
      const service = this.serviceList.find(s => s.id === serviceId)
      if (service) {
        this.orderForm.items[index].service_name = service.name
        this.orderForm.items[index].unit_price = parseFloat(service.price)
        this.calculateSubtotal(index)
      }
    },
    calculateSubtotal(index) {
      const item = this.orderForm.items[index]
      item.subtotal = item.unit_price * item.quantity
      this.calculateTotal()
    },
    calculateTotal() {
      const total = this.orderForm.items.reduce((sum, item) => sum + item.subtotal, 0)
      this.orderForm.total_amount = parseFloat(total.toFixed(2))
      this.calculateActual()
    },
    calculateActual() {
      this.orderForm.actual_amount = parseFloat(
        (this.orderForm.total_amount - this.orderForm.discount).toFixed(2)
      )
    },
    handleSubmit() {
      this.$refs.orderForm.validate(valid => {
        if (valid) {
          if (this.orderForm.items.length === 0) {
            this.$message.warning('请至少添加一个服务项目')
            return
          }
          for (let item of this.orderForm.items) {
            if (!item.service_id || !item.service_name) {
              this.$message.warning('请完善所有服务项目信息')
              return
            }
          }
          
          this.submitting = true
          const request = this.isEdit
            ? orderApi.update(this.currentId, this.orderForm)
            : orderApi.create(this.orderForm)
          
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
      this.orderForm = {
        customer_id: '',
        pet_id: '',
        total_amount: 0,
        discount: 0,
        actual_amount: 0,
        paid_amount: 0,
        payment_method: '',
        status: '待支付',
        remark: '',
        items: []
      }
      this.$refs.orderForm && this.$refs.orderForm.resetFields()
    },
    getStatusTagType(status) {
      const types = {
        '待支付': 'warning',
        '进行中': 'primary',
        '已完成': 'success',
        '已取消': 'info'
      }
      return types[status] || ''
    },
    formatDate(date) {
      return this.$dayjs(date).format('YYYY-MM-DD HH:mm:ss')
    }
  }
}
</script>

<style lang="scss" scoped>
.detail-content {
  padding: 10px;
}
</style>
