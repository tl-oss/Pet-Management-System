import Vue from 'vue'
import Vuex from 'vuex'

Vue.use(Vuex)

const state = {
  token: localStorage.getItem('token') || '',
  username: localStorage.getItem('username') || '',
  name: localStorage.getItem('name') || '',
  role: localStorage.getItem('role') || ''
}

const mutations = {
  SET_TOKEN(state, token) {
    state.token = token
    localStorage.setItem('token', token)
  },
  SET_USER(state, user) {
    state.username = user.username
    state.name = user.name
    state.role = user.role
    localStorage.setItem('username', user.username)
    localStorage.setItem('name', user.name)
    localStorage.setItem('role', user.role)
  },
  CLEAR_AUTH(state) {
    state.token = ''
    state.username = ''
    state.name = ''
    state.role = ''
    localStorage.removeItem('token')
    localStorage.removeItem('username')
    localStorage.removeItem('name')
    localStorage.removeItem('role')
  }
}

const actions = {
  login({ commit }, userData) {
    commit('SET_TOKEN', userData.access_token)
    commit('SET_USER', userData)
  },
  logout({ commit }) {
    commit('CLEAR_AUTH')
  }
}

const getters = {
  token: state => state.token,
  username: state => state.username,
  userName: state => state.name,
  userRole: state => state.role,
  isLoggedIn: state => !!state.token,
  isAdmin: state => state.role === 'admin'
}

export default new Vuex.Store({
  state,
  mutations,
  actions,
  getters
})
