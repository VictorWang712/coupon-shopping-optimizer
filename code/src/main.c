#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef long long ll; // Use long long for all monetary and count values 

typedef struct {
    ll cost; // The cost of the item after coupon 
    int idx; // The index of the item type 
} HeapNode;

typedef struct {
    HeapNode *a; // Array of heap nodes 
    int sz; // Current size of the heap 
    int cap; // Capacity of the heap 
} MinHeap;

MinHeap *heap_create(int cap) { // Create a min-heap with given capacity 
    MinHeap *h = (MinHeap*) malloc(sizeof(MinHeap)); // Allocate memory for heap struct 
    h->cap = (cap > 16) ? cap : 16; // Ensure minimum capacity is 16 
    h->a = (HeapNode*) malloc(sizeof(HeapNode) * (h->cap + 1)); // Allocate array for heap nodes 
    h->sz = 0; // Initialize heap size to zero 
    return h; // Return pointer to created heap 
}

void heap_free(MinHeap *h) { // Free memory used by the heap 
    if (!h) return; // Do nothing if heap is NULL 
    free(h->a); // Free the array of heap nodes 
    free(h); // Free the heap struct itself 
}

void heap_swap(HeapNode *x, HeapNode *y) { // Swap two heap nodes 
    HeapNode tmp = *x; // Store x in temporary variable 
    *x = *y; // Assign y to x 
    *y = tmp; // Assign tmp (original x) to y 
}

void heap_push(MinHeap *h, HeapNode node) { // Insert a node into the heap 
    if (h->sz + 1 > h->cap) { // If heap is full, double its capacity 
        int newcap = h->cap * 2; // Calculate new capacity 
        h->a = (HeapNode*) realloc(h->a, sizeof(HeapNode) * (newcap + 1)); // Reallocate array 
        h->cap = newcap; // Update capacity 
    }
    int i = ++h->sz; // Increase heap size and get index for new node 
    h->a[i] = node; // Place new node at the end 
    while (i > 1) { // Bubble up to maintain heap property 
        int p = i >> 1; // Parent index 
        if (h->a[p].cost <= h->a[i].cost) break; // Stop if parent is smaller 
        heap_swap(&h->a[p], &h->a[i]); // Swap with parent 
        i = p; // Move up to parent 
    }
}

int heap_empty(MinHeap *h) { // Check if heap is empty 
    return h->sz == 0; // Return 1 if empty, 0 otherwise 
}

HeapNode heap_pop(MinHeap *h) { // Remove and return the smallest node 
    HeapNode ret = h->a[1]; // Take the root node 
    h->a[1] = h->a[h->sz--]; // Move last node to root and decrease size 
    int i = 1; // Start from the root 
    while (1) { // Bubble down to maintain heap property 
        int l = i << 1; // Left child index 
        int r = l + 1; // Right child index 
        int smallest = i; // Assume current node is smallest 
        if (l <= h->sz && h->a[l].cost < h->a[smallest].cost) smallest = l; // Compare with left child 
        if (r <= h->sz && h->a[r].cost < h->a[smallest].cost) smallest = r; // Compare with right child 
        if (smallest == i) break; // Stop if heap property is satisfied 
        heap_swap(&h->a[i], &h->a[smallest]); // Swap with smallest child 
        i = smallest; // Move down to child 
    }
    return ret; // Return the removed node 
}

int cmp_ll_asc(const void *a, const void *b) { // Compare two ll values ascending 
    ll x = *(const ll*)a; // Dereference first value 
    ll y = *(const ll*)b; // Dereference second value 
    if (x < y) return -1; // Return -1 if x < y 
    if (x > y) return 1; // Return 1 if x > y 
    return 0; // Return 0 if equal 
}

int cmp_ll_desc(const void *a, const void *b) { // Compare two ll values descending 
    ll x = *(const ll*)a; // Dereference first value 
    ll y = *(const ll*)b; // Dereference second value 
    if (x > y) return -1; // Return -1 if x > y 
    if (x < y) return 1; // Return 1 if x < y 
    return 0; // Return 0 if equal 
}

int main() {
    int N; // Number of item types 
    long long D; // Total money available 
    if (scanf("%d %lld", &N, &D) != 2) { // Read N and D from input 
        fprintf(stderr, "Failed to read N and D\n"); // Print error if input fails 
        return 1; // Exit with error code 
    }
    ll *prices = (ll*) malloc(sizeof(ll) * N); // Allocate array for item prices 
    ll *coupons = (ll*) malloc(sizeof(ll) * N); // Allocate array for coupon values 
    for (int i = 0; i < N; ++i) { // Read prices for all items 
        scanf("%lld", &prices[i]); // Store each price 
    }
    for (int i = 0; i < N; ++i) { // Read coupon values 
        scanf("%lld", &coupons[i]); // Store each coupon 
    }

    qsort(prices, N, sizeof(ll), cmp_ll_asc); // Sort prices in ascending order 
    qsort(coupons, N, sizeof(ll), cmp_ll_desc); // Sort coupons in descending order 

    MinHeap *h = heap_create(N + 16); // Create a min-heap for item costs 
    int *taken = (int*) calloc(N, sizeof(int)); // Array to track copies taken per item 

    for (int j = 0; j < N; ++j) { // For each item type 
        ll cost; // Variable to store cost after coupon 
        if (N >= 1) { // If there is at least one coupon 
            cost = prices[j] - coupons[0]; // Use the largest coupon for first copy 
        } else {
            cost = prices[j]; // No coupon available 
        }
        if (cost < 0) cost = 0; // Ensure cost is not negative 
        HeapNode node; // Create heap node for this item 
        node.cost = cost; // Set cost in node 
        node.idx = j; // Set item index in node 
        heap_push(h, node); // Push node into heap 
    }

    long long remaining = D; // Track remaining money 
    long long total_items = 0; // Track total items bought 

    while (!heap_empty(h)) { // Continue while there are affordable items 
        HeapNode top = heap_pop(h); // Get the cheapest available item 
        if (top.cost > remaining) { // If cannot afford this item 
            break; // Stop buying 
        }
        remaining -= top.cost; // Deduct cost from remaining money 
        int j = top.idx; // Get item index 
        taken[j] += 1; // Increment count of this item bought 
        total_items += 1; // Increment total items bought 

        int t = taken[j] + 1; // Next copy number for this item (1-indexed) 
        ll next_cost; // Cost for next copy 
        if (t <= N) { // If coupon is available for next copy 
            next_cost = prices[j] - coupons[t - 1]; // Apply next largest coupon 
        } else {
            next_cost = prices[j]; // No coupon left, pay full price 
        }
        if (next_cost < 0) next_cost = 0; // Ensure cost is not negative 
        HeapNode next_node; // Create node for next copy 
        next_node.cost = next_cost; // Set cost 
        next_node.idx = j; // Set item index 
        heap_push(h, next_node); // Push next copy into heap 
    }

    printf("%lld %lld\n", total_items, remaining); // Output total items bought and money left 

    heap_free(h); // Free heap memory 
    free(prices); // Free prices array 
    free(coupons); // Free coupons array 
    free(taken); // Free taken array 

    return 0;
}
