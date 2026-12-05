def merge_sort(parcels):

    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if (left[i].deadline < right[j].deadline or
            (left[i].deadline == right[j].deadline and
             left[i].value >= right[j].value)):

            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

if __name__ == "__main__":

    from data import get_sample_parcels

    parcels = get_sample_parcels()

    print("Before Sorting:")

    for parcel in parcels:
        parcel.show()

    sorted_parcels = merge_sort(parcels)

    print("\nAfter Sorting:")

    for parcel in sorted_parcels:
        parcel.show()
