// API Base URL
const API_BASE_URL = 'http://localhost:8000/api';

// Tab Management
function showTab(tabName) {
    // Hide all tabs
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => tab.classList.remove('active'));

    // Remove active class from all buttons
    const buttons = document.querySelectorAll('.tab-button');
    buttons.forEach(btn => btn.classList.remove('active'));

    // Show selected tab
    document.getElementById(`${tabName}-tab`).classList.add('active');

    // Add active class to clicked button
    event.target.classList.add('active');

    logToConsole(`Switched to ${tabName} tab`, 'info');
}

// Console Logging
function logToConsole(message, type = 'info') {
    const consoleOutput = document.getElementById('console-output');
    const timestamp = new Date().toLocaleTimeString();
    const line = document.createElement('div');
    line.className = `console-line console-${type}`;
    line.textContent = `[${timestamp}] ${message}`;
    consoleOutput.appendChild(line);
    consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

function clearConsole() {
    document.getElementById('console-output').innerHTML = '';
    logToConsole('Console cleared', 'info');
}

// API Helper Functions
async function apiRequest(endpoint, method = 'GET', body = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            }
        };

        if (body) {
            options.body = JSON.stringify(body);
        }

        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'API request failed');
        }

        return data;
    } catch (error) {
        logToConsole(`Error: ${error.message}`, 'error');
        throw error;
    }
}

// Hash Table Functions
async function initHashTable() {
    const capacity = parseInt(document.getElementById('ht-capacity').value);
    const strategy = document.getElementById('ht-strategy').value;

    // Check if hash table might have existing data
    try {
        const statsCheck = await apiRequest('/hashtable/statistics', 'GET');
        if (statsCheck.size > 0) {
            const confirmInit = confirm(
                `⚠️ WARNING: Hash table contains ${statsCheck.size} items!\n\n` +
                `Reinitializing will DELETE ALL existing data.\n\n` +
                `Do you want to continue?`
            );
            if (!confirmInit) {
                logToConsole('Initialization cancelled - data preserved', 'info');
                return;
            }
        }
    } catch (error) {
        // Hash table not initialized yet, proceed
    }

    logToConsole(`Initializing hash table with capacity=${capacity}, strategy=${strategy}...`, 'info');

    try {
        const result = await apiRequest('/hashtable/init', 'POST', {
            capacity: capacity,
            collision_strategy: strategy
        });

        logToConsole(result.message, 'success');
    } catch (error) {
        logToConsole(`Failed to initialize hash table: ${error.message}`, 'error');
    }
}

async function hashTableInsert() {
    const key = document.getElementById('ht-insert-key').value;
    const value = document.getElementById('ht-insert-value').value;

    if (!key || !value) {
        logToConsole('Please enter both key and value', 'warning');
        return;
    }

    logToConsole(`Inserting key="${key}", value="${value}"...`, 'info');

    try {
        const result = await apiRequest('/hashtable/insert', 'POST', { key, value });
        logToConsole(`${result.message} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');

        // Clear input fields
        document.getElementById('ht-insert-key').value = '';
        document.getElementById('ht-insert-value').value = '';
    } catch (error) {
        logToConsole(`Insert failed: ${error.message}`, 'error');
    }
}

async function hashTableBulkInsert() {
    const count = parseInt(document.getElementById('ht-bulk-count').value);

    logToConsole(`Generating ${count} test items...`, 'info');

    try {
        // Check if hash table exists, if not initialize it
        // This prevents creating a new instance if user already has data from single inserts
        try {
            const statsCheck = await apiRequest('/hashtable/statistics', 'GET');
            logToConsole(`Hash table already initialized with ${statsCheck.size} items`, 'info');
        } catch (error) {
            // Hash table not initialized, create it
            await apiRequest('/hashtable/init', 'POST', {
                capacity: 101,
                collision_strategy: document.getElementById('ht-strategy')?.value || 'chaining'
            });
            logToConsole(`Hash table initialized for bulk insert`, 'info');
        }

        // Generate test data
        const testData = await apiRequest('/performance/generate-data', 'POST', {
            count: count,
            key_prefix: 'key'
        });

        logToConsole(`Inserting ${testData.count} items...`, 'info');

        // Bulk insert
        const result = await apiRequest('/hashtable/bulk-insert', 'POST', {
            items: testData.items
        });

        logToConsole(`Bulk insert complete: ${result.success_count}/${result.total_items} items inserted (${result.execution_time_ms.toFixed(2)} ms)`, 'success');

        if (result.failed_count > 0) {
            logToConsole(`${result.failed_count} items failed to insert`, 'warning');
        }

        logToConsole(`💡 TIP: Don't click "Initialize Hash Table" again or you'll lose your data!`, 'warning');
    } catch (error) {
        logToConsole(`Bulk insert failed: ${error.message}`, 'error');
    }
}

async function hashTableSearch() {
    const key = document.getElementById('ht-search-key').value;

    if (!key) {
        logToConsole('Please enter a key to search', 'warning');
        return;
    }

    logToConsole(`Searching for key="${key}"...`, 'info');

    try {
        const result = await apiRequest('/hashtable/search', 'POST', { key });

        if (result.found) {
            logToConsole(`Found: ${JSON.stringify(result.value)} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');
        } else {
            logToConsole(`Key not found (${result.execution_time_ms.toFixed(4)} ms)`, 'warning');
        }
    } catch (error) {
        logToConsole(`Search failed: ${error.message}`, 'error');
    }
}

async function hashTableDelete() {
    const key = document.getElementById('ht-delete-key').value;

    if (!key) {
        logToConsole('Please enter a key to delete', 'warning');
        return;
    }

    logToConsole(`Deleting key="${key}"...`, 'info');

    try {
        const result = await apiRequest('/hashtable/delete', 'POST', { key });
        logToConsole(`${result.message} (${result.execution_time_ms.toFixed(4)} ms)`, result.success ? 'success' : 'warning');

        // Clear input field
        document.getElementById('ht-delete-key').value = '';
    } catch (error) {
        logToConsole(`Delete failed: ${error.message}`, 'error');
    }
}

async function hashTableGetStats() {
    logToConsole('Fetching hash table statistics...', 'info');

    try {
        const result = await apiRequest('/hashtable/statistics', 'GET');
        const stats = result.statistics;

        const statsHtml = `
            <div class="stat-item">
                <span class="stat-label">Capacity:</span>
                <span class="stat-value">${stats.capacity}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Size:</span>
                <span class="stat-value">${stats.size}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Load Factor:</span>
                <span class="stat-value">${stats.load_factor.toFixed(4)}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Collision Count:</span>
                <span class="stat-value">${stats.collision_count}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Collision Strategy:</span>
                <span class="stat-value">${stats.collision_strategy}</span>
            </div>
            ${stats.max_chain_length !== undefined ? `
                <div class="stat-item">
                    <span class="stat-label">Max Chain Length:</span>
                    <span class="stat-value">${stats.max_chain_length}</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">Avg Chain Length:</span>
                    <span class="stat-value">${stats.avg_chain_length.toFixed(4)}</span>
                </div>
            ` : ''}
        `;

        document.getElementById('ht-stats').innerHTML = statsHtml;
        logToConsole('Statistics retrieved successfully', 'success');
    } catch (error) {
        logToConsole(`Failed to get statistics: ${error.message}`, 'error');
    }
}

async function hashTableGetItems() {
    logToConsole('Fetching all items...', 'info');

    try {
        const result = await apiRequest('/hashtable/items', 'GET');
        const items = result.items;

        if (items.length === 0) {
            document.getElementById('ht-items').innerHTML = '<p>No items in hash table</p>';
            logToConsole('Hash table is empty', 'info');
            return;
        }

        let itemsHtml = `<h4>Total Items: ${items.length}</h4>`;
        items.forEach(item => {
            itemsHtml += `
                <div class="item-card">
                    <div class="item-key">Key: ${item.key}</div>
                    <div class="item-value">Value: ${JSON.stringify(item.value)}</div>
                </div>
            `;
        });

        document.getElementById('ht-items').innerHTML = itemsHtml;
        logToConsole(`Retrieved ${items.length} items`, 'success');
    } catch (error) {
        logToConsole(`Failed to get items: ${error.message}`, 'error');
    }
}

async function hashTableClear() {
    if (!confirm('Are you sure you want to clear all items from the hash table?')) {
        return;
    }

    logToConsole('Clearing hash table...', 'info');

    try {
        const result = await apiRequest('/hashtable/clear', 'POST');
        logToConsole(result.message, 'success');

        // Clear displays
        document.getElementById('ht-stats').innerHTML = '';
        document.getElementById('ht-items').innerHTML = '';
    } catch (error) {
        logToConsole(`Failed to clear hash table: ${error.message}`, 'error');
    }
}

// Priority Queue Functions
async function initPriorityQueue() {
    const heapType = document.getElementById('pq-type').value;

    logToConsole(`Initializing priority queue with heap_type=${heapType}...`, 'info');

    try {
        const result = await apiRequest('/priorityqueue/init', 'POST', {
            heap_type: heapType
        });

        logToConsole(result.message, 'success');
    } catch (error) {
        logToConsole(`Failed to initialize priority queue: ${error.message}`, 'error');
    }
}

async function priorityQueueInsert() {
    const value = document.getElementById('pq-insert-value').value;
    const priority = parseFloat(document.getElementById('pq-insert-priority').value);

    if (!value || isNaN(priority)) {
        logToConsole('Please enter both value and priority', 'warning');
        return;
    }

    logToConsole(`Inserting value="${value}", priority=${priority}...`, 'info');

    try {
        const result = await apiRequest('/priorityqueue/insert', 'POST', { value, priority });
        logToConsole(`${result.message} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');

        // Clear input fields
        document.getElementById('pq-insert-value').value = '';
        document.getElementById('pq-insert-priority').value = '';
    } catch (error) {
        logToConsole(`Insert failed: ${error.message}`, 'error');
    }
}

async function priorityQueueBulkInsert() {
    const count = parseInt(document.getElementById('pq-bulk-count').value);

    logToConsole(`Generating ${count} test items...`, 'info');

    try {
        // Generate random items with priorities
        const items = [];
        for (let i = 0; i < count; i++) {
            items.push({
                value: `Task_${i}`,
                priority: Math.random() * 100
            });
        }

        logToConsole(`Inserting ${items.length} items...`, 'info');

        // Bulk insert
        const result = await apiRequest('/priorityqueue/bulk-insert', 'POST', { items });

        logToConsole(`Bulk insert complete: ${result.success_count}/${result.total_items} items inserted (${result.execution_time_ms.toFixed(2)} ms)`, 'success');

        if (result.failed_count > 0) {
            logToConsole(`${result.failed_count} items failed to insert`, 'warning');
        }
    } catch (error) {
        logToConsole(`Bulk insert failed: ${error.message}`, 'error');
    }
}

async function priorityQueueExtract() {
    logToConsole('Extracting highest priority item...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/extract', 'POST');

        if (result.success) {
            logToConsole(`Extracted: value="${result.value}", priority=${result.priority} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');
        } else {
            logToConsole(result.message, 'warning');
        }
    } catch (error) {
        logToConsole(`Extract failed: ${error.message}`, 'error');
    }
}

async function priorityQueuePeek() {
    logToConsole('Peeking at highest priority item...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/peek', 'GET');

        if (result.success) {
            logToConsole(`Top item: value="${result.value}", priority=${result.priority} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');
        } else {
            logToConsole(result.message, 'warning');
        }
    } catch (error) {
        logToConsole(`Peek failed: ${error.message}`, 'error');
    }
}

async function priorityQueueSearch() {
    const value = document.getElementById('pq-search-value').value;

    if (!value) {
        logToConsole('Please enter a value to search', 'warning');
        return;
    }

    logToConsole(`Searching for value="${value}"...`, 'info');

    try {
        const result = await apiRequest('/priorityqueue/search', 'POST', { value });

        if (result.success) {
            logToConsole(`Found: priority=${result.priority} (${result.execution_time_ms.toFixed(4)} ms)`, 'success');
        } else {
            logToConsole(`Value not found (${result.execution_time_ms.toFixed(4)} ms)`, 'warning');
        }
    } catch (error) {
        logToConsole(`Search failed: ${error.message}`, 'error');
    }
}

async function priorityQueueDelete() {
    const value = document.getElementById('pq-delete-value').value;

    if (!value) {
        logToConsole('Please enter a value to delete', 'warning');
        return;
    }

    logToConsole(`Deleting value="${value}"...`, 'info');

    try {
        const result = await apiRequest('/priorityqueue/delete', 'POST', { value });
        logToConsole(`${result.message} (${result.execution_time_ms.toFixed(4)} ms)`, result.success ? 'success' : 'warning');

        // Clear input field
        document.getElementById('pq-delete-value').value = '';
    } catch (error) {
        logToConsole(`Delete failed: ${error.message}`, 'error');
    }
}

async function priorityQueueGetStats() {
    logToConsole('Fetching priority queue statistics...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/statistics', 'GET');
        const stats = result.statistics;

        let statsHtml = `
            <div class="stat-item">
                <span class="stat-label">Size:</span>
                <span class="stat-value">${stats.size}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Heap Type:</span>
                <span class="stat-value">${stats.heap_type}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Is Empty:</span>
                <span class="stat-value">${stats.is_empty ? 'Yes' : 'No'}</span>
            </div>
        `;

        if (!stats.is_empty) {
            statsHtml += `
                <div class="stat-item">
                    <span class="stat-label">Min Priority:</span>
                    <span class="stat-value">${stats.min_priority.toFixed(2)}</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">Max Priority:</span>
                    <span class="stat-value">${stats.max_priority.toFixed(2)}</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">Avg Priority:</span>
                    <span class="stat-value">${stats.avg_priority.toFixed(2)}</span>
                </div>
            `;
        }

        document.getElementById('pq-stats').innerHTML = statsHtml;
        logToConsole('Statistics retrieved successfully', 'success');
    } catch (error) {
        logToConsole(`Failed to get statistics: ${error.message}`, 'error');
    }
}

async function priorityQueueGetItems() {
    logToConsole('Fetching all items...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/items', 'GET');
        const items = result.items;

        if (items.length === 0) {
            document.getElementById('pq-items').innerHTML = '<p>No items in priority queue</p>';
            logToConsole('Priority queue is empty', 'info');
            return;
        }

        let itemsHtml = `<h4>Total Items: ${items.length}</h4>`;
        items.forEach(item => {
            itemsHtml += `
                <div class="item-card">
                    <div class="item-key">Value: ${item.value}</div>
                    <div class="item-value">Priority: ${item.priority}</div>
                </div>
            `;
        });

        document.getElementById('pq-items').innerHTML = itemsHtml;
        logToConsole(`Retrieved ${items.length} items`, 'success');
    } catch (error) {
        logToConsole(`Failed to get items: ${error.message}`, 'error');
    }
}

async function priorityQueueGetItemsSorted() {
    logToConsole('Fetching all items (sorted by priority)...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/items-sorted', 'GET');
        const items = result.items;

        if (items.length === 0) {
            document.getElementById('pq-items').innerHTML = '<p>No items in priority queue</p>';
            logToConsole('Priority queue is empty', 'info');
            return;
        }

        let itemsHtml = `<h4>Total Items (Sorted): ${items.length}</h4>`;
        items.forEach((item, index) => {
            itemsHtml += `
                <div class="item-card">
                    <div class="item-key">#${index + 1} - Value: ${item.value}</div>
                    <div class="item-value">Priority: ${item.priority}</div>
                </div>
            `;
        });

        document.getElementById('pq-items').innerHTML = itemsHtml;
        logToConsole(`Retrieved ${items.length} sorted items`, 'success');
    } catch (error) {
        logToConsole(`Failed to get sorted items: ${error.message}`, 'error');
    }
}

async function priorityQueueClear() {
    if (!confirm('Are you sure you want to clear all items from the priority queue?')) {
        return;
    }

    logToConsole('Clearing priority queue...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/clear', 'POST');
        logToConsole(result.message, 'success');

        // Clear displays
        document.getElementById('pq-stats').innerHTML = '';
        document.getElementById('pq-items').innerHTML = '';
    } catch (error) {
        logToConsole(`Failed to clear priority queue: ${error.message}`, 'error');
    }
}

async function priorityQueueVerify() {
    logToConsole('Verifying heap property...', 'info');

    try {
        const result = await apiRequest('/priorityqueue/verify', 'GET');

        if (result.is_valid) {
            logToConsole('✓ Heap property is VALID', 'success');
        } else {
            logToConsole('✗ Heap property is INVALID', 'error');
        }
    } catch (error) {
        logToConsole(`Verification failed: ${error.message}`, 'error');
    }
}

// Performance Comparison Functions
async function runPerformanceComparison() {
    const datasetSize = parseInt(document.getElementById('perf-dataset-size').value);
    const searchCount = parseInt(document.getElementById('perf-search-count').value);
    const strategy = document.getElementById('perf-strategy').value;

    logToConsole(`Starting performance comparison: dataset_size=${datasetSize}, searches=${searchCount}, strategy=${strategy}...`, 'info');

    const resultsDiv = document.getElementById('performance-results');
    resultsDiv.innerHTML = '<p>Running performance test... Please wait...</p>';

    try {
        const result = await apiRequest('/performance/compare', 'POST', {
            dataset_size: datasetSize,
            search_count: searchCount,
            collision_strategy: strategy
        });

        const data = result.results;

        const resultsHtml = `
            <div class="speedup-highlight">
                Speedup: ${data.comparison.speedup.toFixed(2)}x faster
                <br>
                <small>Hash Table is ${data.comparison.performance_improvement_percent.toFixed(2)}% faster than Linear Search</small>
            </div>
            
            <div class="performance-comparison">
                <div class="comparison-card">
                    <h4>Hash Table Performance</h4>
                    <div class="metric">
                        <span class="metric-label">Insert Time:</span>
                        <span class="metric-value">${data.hash_table.insert_time_ms.toFixed(4)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Total Search Time:</span>
                        <span class="metric-value">${data.hash_table.total_search_time_ms.toFixed(4)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Avg Search Time:</span>
                        <span class="metric-value">${data.hash_table.avg_search_time_ms.toFixed(6)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Min Search Time:</span>
                        <span class="metric-value">${data.hash_table.min_search_time_ms.toFixed(6)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Max Search Time:</span>
                        <span class="metric-value">${data.hash_table.max_search_time_ms.toFixed(6)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Load Factor:</span>
                        <span class="metric-value">${data.hash_table.statistics.load_factor.toFixed(4)}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Collisions:</span>
                        <span class="metric-value">${data.hash_table.statistics.collision_count}</span>
                    </div>
                </div>
                
                <div class="comparison-card">
                    <h4>Linear Search Performance</h4>
                    <div class="metric">
                        <span class="metric-label">Total Search Time:</span>
                        <span class="metric-value">${data.linear_search.total_search_time_ms.toFixed(4)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Avg Search Time:</span>
                        <span class="metric-value">${data.linear_search.avg_search_time_ms.toFixed(6)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Min Search Time:</span>
                        <span class="metric-value">${data.linear_search.min_search_time_ms.toFixed(6)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Max Search Time:</span>
                        <span class="metric-value">${data.linear_search.max_search_time_ms.toFixed(6)} ms</span>
                    </div>
                </div>
                
                <div class="comparison-card">
                    <h4>Comparison Summary</h4>
                    <div class="metric">
                        <span class="metric-label">Dataset Size:</span>
                        <span class="metric-value">${data.dataset_size}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Search Count:</span>
                        <span class="metric-value">${data.search_count}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Time Saved:</span>
                        <span class="metric-value">${data.comparison.time_saved_ms.toFixed(4)} ms</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Speedup Factor:</span>
                        <span class="metric-value">${data.comparison.speedup.toFixed(2)}x</span>
                    </div>
                </div>
            </div>
        `;

        resultsDiv.innerHTML = resultsHtml;
        logToConsole(`Performance comparison complete: Hash Table is ${data.comparison.speedup.toFixed(2)}x faster`, 'success');
    } catch (error) {
        resultsDiv.innerHTML = `<p class="console-error">Error: ${error.message}</p>`;
        logToConsole(`Performance comparison failed: ${error.message}`, 'error');
    }
}

async function runStressTest() {
    const maxItems = parseInt(document.getElementById('stress-max-items').value);
    const strategy = document.getElementById('stress-strategy').value;

    logToConsole(`Starting stress test: max_items=${maxItems}, strategy=${strategy}...`, 'info');

    const resultsDiv = document.getElementById('performance-results');
    resultsDiv.innerHTML = '<p>Running stress test... Please wait...</p>';

    try {
        const result = await apiRequest('/performance/stress-test', 'POST', {
            max_items: maxItems,
            collision_strategy: strategy
        });

        const data = result.results;

        const resultsHtml = `
            <div class="comparison-card">
                <h4>Stress Test Results</h4>
                <div class="metric">
                    <span class="metric-label">Total Items:</span>
                    <span class="metric-value">${data.total_items}</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Collision Strategy:</span>
                    <span class="metric-value">${data.collision_strategy}</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Avg Insert Time:</span>
                    <span class="metric-value">${data.avg_insert_time_ms.toFixed(6)} ms</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Max Insert Time:</span>
                    <span class="metric-value">${data.max_insert_time_ms.toFixed(6)} ms</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Final Load Factor:</span>
                    <span class="metric-value">${data.final_statistics.load_factor.toFixed(4)}</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Total Collisions:</span>
                    <span class="metric-value">${data.final_statistics.collision_count}</span>
                </div>
            </div>
        `;

        resultsDiv.innerHTML = resultsHtml;
        logToConsole(`Stress test complete: ${data.total_items} items inserted`, 'success');
    } catch (error) {
        resultsDiv.innerHTML = `<p class="console-error">Error: ${error.message}</p>`;
        logToConsole(`Stress test failed: ${error.message}`, 'error');
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    logToConsole('Application loaded successfully', 'success');
    logToConsole('API Base URL: ' + API_BASE_URL, 'info');
});

