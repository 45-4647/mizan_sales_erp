/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, onMounted, useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

/**
 * Mizan Tech Institute - Sales Dashboard Component
 * Mizan Institute - Sales ERP
 */
class MizanSalesDashboard extends Component {
    static template = "mizan_sales.Dashboard";

    setup() {
        this.rpc = useService("rpc");
        this.state = useState({
            loading: true,
            revenue: 0,
            growth: 0,
            hotLeads: 0,
            pendingQuotes: 0,
            totalOrders: 0,
            topCustomers: [],
        });

        onMounted(() => {
            this._loadDashboardData();
        });
    }

    async _loadDashboardData() {
        try {
            const data = await this.rpc("/mizan/dashboard/data", {});
            this.state.revenue = data.this_month_revenue;
            this.state.growth = data.growth_percent;
            this.state.hotLeads = data.hot_leads;
            this.state.pendingQuotes = data.pending_quotes;
            this.state.totalOrders = data.total_orders_this_month;
            this.state.topCustomers = data.top_customers;
            this.state.loading = false;
        } catch (error) {
            console.error("Mizan Dashboard: Failed to load data", error);
            this.state.loading = false;
        }
    }

    formatCurrency(amount) {
        return new Intl.NumberFormat("en-ET", {
            style: "currency",
            currency: "ETB",
            minimumFractionDigits: 2,
        }).format(amount);
    }

    getGrowthClass() {
        return this.state.growth >= 0 ? "text-success" : "text-danger";
    }

    getGrowthIcon() {
        return this.state.growth >= 0 ? "fa-arrow-up" : "fa-arrow-down";
    }
}

registry.category("actions").add("mizan_sales_dashboard", MizanSalesDashboard);
