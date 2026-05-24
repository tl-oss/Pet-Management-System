import request from '@/utils/request'

export const authApi = {
  login(data) {
    return request({
      url: '/api/auth/login',
      method: 'post',
      data
    })
  }
}

export const dashboardApi = {
  getStats() {
    return request({
      url: '/api/dashboard/stats',
      method: 'get'
    })
  }
}

export const employeeApi = {
  getList(params) {
    return request({
      url: '/api/employees',
      method: 'get',
      params
    })
  },
  getAll() {
    return request({
      url: '/api/employees/all',
      method: 'get'
    })
  },
  getById(id) {
    return request({
      url: `/api/employees/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/employees',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/employees/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/employees/${id}`,
      method: 'delete'
    })
  }
}

export const customerApi = {
  getList(params) {
    return request({
      url: '/api/customers',
      method: 'get',
      params
    })
  },
  getAll(params) {
    return request({
      url: '/api/customers/all',
      method: 'get',
      params
    })
  },
  getById(id) {
    return request({
      url: `/api/customers/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/customers',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/customers/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/customers/${id}`,
      method: 'delete'
    })
  }
}

export const petApi = {
  getList(params) {
    return request({
      url: '/api/pets',
      method: 'get',
      params
    })
  },
  getAll(params) {
    return request({
      url: '/api/pets/all',
      method: 'get',
      params
    })
  },
  getById(id) {
    return request({
      url: `/api/pets/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/pets',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/pets/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/pets/${id}`,
      method: 'delete'
    })
  }
}

export const serviceApi = {
  getList(params) {
    return request({
      url: '/api/services',
      method: 'get',
      params
    })
  },
  getAll(params) {
    return request({
      url: '/api/services/all',
      method: 'get',
      params
    })
  },
  getById(id) {
    return request({
      url: `/api/services/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/services',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/services/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/services/${id}`,
      method: 'delete'
    })
  }
}

export const medicalRecordApi = {
  getList(params) {
    return request({
      url: '/api/medical-records',
      method: 'get',
      params
    })
  },
  getById(id) {
    return request({
      url: `/api/medical-records/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/medical-records',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/medical-records/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/medical-records/${id}`,
      method: 'delete'
    })
  }
}

export const orderApi = {
  getList(params) {
    return request({
      url: '/api/orders',
      method: 'get',
      params
    })
  },
  getById(id) {
    return request({
      url: `/api/orders/${id}`,
      method: 'get'
    })
  },
  create(data) {
    return request({
      url: '/api/orders',
      method: 'post',
      data
    })
  },
  update(id, data) {
    return request({
      url: `/api/orders/${id}`,
      method: 'put',
      data
    })
  },
  delete(id) {
    return request({
      url: `/api/orders/${id}`,
      method: 'delete'
    })
  }
}
