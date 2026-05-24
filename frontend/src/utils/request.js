import axios from 'axios'
import { Message } from 'element-ui'
import store from '@/store'
import router from '@/router'

let isRefreshing = false

const service = axios.create({
  baseURL: '/',
  timeout: 15000
})

service.interceptors.request.use(
  config => {
    const token = store.getters.token
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`
    }
    return config
  },
  error => {
    console.error('Request error:', error)
    return Promise.reject(error)
  }
)

service.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    console.error('Response error:', error)
    
    if (error.response) {
      const status = error.response.status
      
      if (status === 401) {
        if (!isRefreshing) {
          isRefreshing = true
          store.dispatch('logout')
          
          if (router.currentRoute.path !== '/login') {
            Message.error('登录已过期，请重新登录')
            router.push('/login').catch(err => {
              if (err.name !== 'NavigationDuplicated') {
                console.error('Router push error:', err)
              }
            })
          }
          
          setTimeout(() => {
            isRefreshing = false
          }, 1000)
        }
        return Promise.resolve({ 
          error: true, 
          code: 401, 
          message: '登录已过期',
          handled: true 
        })
      } else if (status === 403) {
        Message.error('您没有权限执行此操作')
      } else if (status === 404) {
        Message.error('请求的资源不存在')
      } else if (status === 400) {
        Message.error(error.response.data.detail || '请求参数错误')
      } else if (status >= 500) {
        Message.error('服务器错误，请稍后重试')
      } else {
        Message.error(error.response.data.detail || error.message)
      }
    } else {
      Message.error('网络错误，请检查网络连接')
    }
    
    return Promise.reject(error)
  }
)

export default service
